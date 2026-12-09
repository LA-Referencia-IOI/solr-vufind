<?php

// Serve the normal VuFind front controller with a benchmark-only configuration.
$root = getenv('BENCH_VUFIND_ROOT');
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if ($path === '/__benchmark_ready') {
    header('Content-Type: text/plain');
    echo 'ready';
    return true;
}
if (is_file($root . '/public' . $path)) {
    return false;
}
$_SERVER['SCRIPT_NAME'] = '/index.php';
$_SERVER['PHP_SELF'] = '/index.php';
$_SERVER['SCRIPT_FILENAME'] = $root . '/public/index.php';
chdir($root);
require $root . '/public/index.php';
