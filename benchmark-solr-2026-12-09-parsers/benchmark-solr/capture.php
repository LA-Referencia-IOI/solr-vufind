<?php

// Run the real VuFind query builders with a transport that never contacts Solr.
$root = realpath($argv[1] ?? '');
if (!$root || !is_file("$root/config/application.php")) {
    throw new InvalidArgumentException('Pass the VuFind checkout path.');
}
chdir($root);
if (getenv('VUFIND_LOCAL_DIR') === false) {
    putenv("VUFIND_LOCAL_DIR=$root/local");
}
$app = require "$root/config/application.php";
$services = $app->getServiceManager();

class BenchmarkClient extends \Laminas\Http\Client
{
    public static array $requests = [];

    public function send(?\Laminas\Http\Request $request = null)
    {
        $request ??= $this->getRequest();
        $uri = $request->getUri();
        $type = $request->getHeaders()->get('Content-Type');
        self::$requests[] = [
            'method' => $request->getMethod(),
            'path' => $uri->getPath() . ($uri->getQuery() ? '?' . $uri->getQuery() : ''),
            'content_type' => $type ? $type->getFieldValue() : $this->getEncType(),
            'body' => $request->getContent(),
        ];
        $response = new \Laminas\Http\Response();
        $response->setStatusCode(200);
        $response->setContent('{"responseHeader":{"status":0,"QTime":0},"response":{"numFound":0,"start":0,"docs":[]}}');
        return $response;
    }
}

$backendManager = $services->get(\VuFind\Search\BackendManager::class);
$runner = $services->get(\VuFind\Search\SearchRunner::class);
$context = $services->get(\VuFind\Config\ConfigManagerInterface::class);
$provider = $services->get(\VuFind\Service\SemanticSearch\BrowserQueryVector::class);
$settings = $context->getConfigArray('embedding')['Embedding'];
$identity = \VuFind\Service\SemanticSearch\BrowserQueryVector::configuration($settings);
$options = $services->get(\VuFind\Search\Options\PluginManager::class);
$tabs = $options->get('Combined')->getTabConfig();
$controller = $services->get('ControllerManager')->get(\VuFind\Controller\CombinedController::class);
$controller->setEvent($app->getMvcEvent());
$adjust = new ReflectionMethod($controller, 'adjustQueryForSettings');
$out = [];
$input = json_decode(stream_get_contents(STDIN), true, flags: JSON_THROW_ON_ERROR);
$searchService = $services->get(\VuFindSearch\Service::class);
$parser = $argv[2] ?? 'knn';
if (!in_array($parser, ['knn', 'vectorSimilarity'], true)) {
    throw new InvalidArgumentException('Unknown vector parser.');
}
$instrumented = [];
foreach (['SemanticSearch', 'HybridSearch'] as $mode) {
    $backend = $backendManager->get($mode);
    // Change only this process's backend object. The live VuFind config stays in place.
    (new ReflectionProperty($backend, 'queryParser'))->setValue($backend, $parser);
    $instrumented[$mode] = $backend;
    $connector = $backend->getConnector();
    $connector->setLogger(new \Psr\Log\NullLogger());
    $backend->setLogger(new \Psr\Log\NullLogger());
    $clientFactory = new ReflectionProperty($connector, 'clientFactory');
    $clientFactory->setValue($connector, static fn ($url) => new BenchmarkClient($url));
}
(new ReflectionProperty($searchService, 'backends'))->setValue($searchService, $instrumented);
foreach ($input as $item) {
    foreach (['SemanticSearch', 'HybridSearch'] as $mode) {
        BenchmarkClient::$requests = [];
        $request = new \Laminas\Http\Request();
        $request->setMethod('POST');
        $request->getQuery()->set('lookfor', $item['text']);
        $request->getHeaders()->addHeaderLine('Content-Type', 'application/json');
        $request->setContent(json_encode($identity + [
            'query' => \VuFind\Service\SemanticSearch\EmbeddingService::normalizeText($item['text']),
            'vector' => $item['vector'],
            'task' => 'retrieval-query',
            'precision' => 'q8',
        ], JSON_THROW_ON_ERROR));
        $app->getMvcEvent()->setRequest($request);
        $adjust->invoke($controller, $tabs[$mode], $options->get($mode)->getHandlerForLabel('AllFields'));
        $provider->withRequest(
            $request,
            fn () => $runner->run($request->getQuery(), $mode)
        );
        if (!BenchmarkClient::$requests) {
            throw new RuntimeException("No Solr request captured for $mode.");
        }
        $out[$item['id']][$mode] = BenchmarkClient::$requests;
    }
}
echo json_encode($out, JSON_THROW_ON_ERROR);
