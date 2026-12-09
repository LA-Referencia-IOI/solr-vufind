# Busca semântica

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | en | 5/5 | 0 | 0 | 0 | 12.60 | 11.00 | 20.00 | 7.00 | 21.00 | 5.24 | 33.00 | 117.00 | 48.94 | 303.04 | 43.41 | 356.43 | 120.89 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | es | 5/5 | 0 | 0 | 0 | 10.00 | 9.00 | 14.40 | 6.00 | 15.00 | 3.16 | 35.00 | 46.05 | 49.95 | 61.10 | 31.41 | 62.86 | 12.44 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | pt | 5/5 | 0 | 0 | 0 | 149.40 | 33.00 | 477.80 | 14.00 | 574.00 | 213.96 | 104.00 | 372.74 | 300.71 | 865.30 | 114.32 | 998.49 | 325.64 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 57.33 | 14.00 | 237.30 | 6.00 | 574.00 | 139.68 | 49.00 | 178.60 | 62.86 | 549.05 | 31.41 | 998.49 | 244.86 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | en | 5/5 | 0 | 0 | 0 | 3.60 | 3.00 | 5.60 | 2.00 | 6.00 | 1.36 | 7.00 | 25.81 | 19.10 | 46.40 | 17.77 | 52.72 | 13.51 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | es | 5/5 | 0 | 0 | 0 | 4.20 | 4.00 | 6.00 | 1.00 | 6.00 | 1.83 | 9.00 | 21.00 | 19.89 | 25.47 | 15.57 | 25.67 | 3.72 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | pt | 5/5 | 0 | 0 | 0 | 7.00 | 4.00 | 14.20 | 2.00 | 15.00 | 5.10 | 9.00 | 30.41 | 27.38 | 44.90 | 17.37 | 45.59 | 11.54 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 4.93 | 4.00 | 12.20 | 1.00 | 15.00 | 3.55 | 9.00 | 25.74 | 19.89 | 47.73 | 15.57 | 52.72 | 11.16 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | en | 5/5 | 0 | 0 | 0 | 6.80 | 6.00 | 11.60 | 4.00 | 13.00 | 3.19 | 11.00 | 23.87 | 23.00 | 31.04 | 18.55 | 32.39 | 4.93 | 42.00 | 37.00 | 0.00 | 101.00 | 8.00 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | es | 5/5 | 0 | 0 | 0 | 8.60 | 7.00 | 14.60 | 4.00 | 16.00 | 4.03 | 14.00 | 25.41 | 23.55 | 33.50 | 18.02 | 35.09 | 5.65 | 31.80 | 35.00 | 0.00 | 80.00 | 7.40 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | pt | 5/5 | 0 | 0 | 0 | 20.40 | 21.00 | 33.00 | 7.00 | 35.00 | 9.54 | 25.00 | 37.03 | 35.03 | 47.11 | 22.13 | 47.39 | 9.16 | 197.40 | 71.00 | 30.00 | 658.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 11.93 | 7.00 | 28.00 | 4.00 | 35.00 | 8.69 | 14.00 | 28.77 | 25.66 | 46.40 | 18.02 | 47.39 | 9.01 | 90.40 | 37.00 | 0.00 | 658.00 | 8.47 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | en | 5/5 | 0 | 0 | 0 | 4.00 | 4.00 | 7.20 | 1.00 | 8.00 | 2.28 | 8.00 | 19.17 | 17.36 | 27.53 | 13.10 | 29.86 | 5.63 | 42.00 | 37.00 | 0.00 | 101.00 | 8.00 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | es | 5/5 | 0 | 0 | 0 | 4.20 | 4.00 | 6.80 | 1.00 | 7.00 | 2.14 | 9.00 | 20.23 | 19.30 | 24.93 | 13.47 | 25.04 | 4.23 | 31.80 | 35.00 | 0.00 | 80.00 | 7.40 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | pt | 5/5 | 0 | 0 | 0 | 4.80 | 4.00 | 7.60 | 2.00 | 8.00 | 2.04 | 9.00 | 20.77 | 19.86 | 25.39 | 14.96 | 25.53 | 3.95 | 197.40 | 71.00 | 30.00 | 658.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 4.33 | 4.00 | 8.00 | 1.00 | 8.00 | 2.18 | 8.00 | 20.06 | 18.88 | 26.83 | 13.10 | 29.86 | 4.71 | 90.40 | 37.00 | 0.00 | 658.00 | 8.47 | 10.00 | 0.00 | 10.00 |
| 9.11 | knn | 1 | en | 5/5 | 0 | 0 | 0 | 74.40 | 63.00 | 121.40 | 50.00 | 133.00 | 30.68 | 121.00 | 136.03 | 136.63 | 183.68 | 89.44 | 190.86 | 35.51 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | es | 5/5 | 0 | 0 | 0 | 28.60 | 24.00 | 45.20 | 17.00 | 49.00 | 11.00 | 40.00 | 59.31 | 53.68 | 82.11 | 38.00 | 83.69 | 17.58 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | pt | 5/5 | 0 | 0 | 0 | 473.20 | 294.00 | 993.20 | 220.00 | 1116.00 | 336.89 | 341.00 | 633.56 | 375.79 | 1304.96 | 295.19 | 1445.77 | 437.60 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 192.07 | 63.00 | 686.20 | 17.00 | 1116.00 | 279.38 | 121.00 | 276.30 | 136.63 | 952.96 | 38.00 | 1445.77 | 359.38 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | en | 5/5 | 0 | 0 | 0 | 2.80 | 3.00 | 4.60 | 1.00 | 5.00 | 1.33 | 6.00 | 17.09 | 16.75 | 19.27 | 14.73 | 19.47 | 1.69 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | es | 5/5 | 0 | 0 | 0 | 3.60 | 3.00 | 5.80 | 1.00 | 6.00 | 1.74 | 8.00 | 19.49 | 18.63 | 23.89 | 13.55 | 23.97 | 3.89 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | pt | 5/5 | 0 | 0 | 0 | 4.40 | 3.00 | 7.80 | 1.00 | 8.00 | 2.65 | 7.00 | 25.02 | 28.17 | 31.65 | 17.28 | 32.42 | 5.96 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 3.60 | 3.00 | 7.30 | 1.00 | 8.00 | 2.09 | 7.00 | 20.53 | 18.63 | 29.72 | 13.55 | 32.42 | 5.37 | 50.00 | 50.00 | 50.00 | 50.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | en | 5/5 | 0 | 0 | 0 | 10.00 | 5.00 | 26.60 | 3.00 | 32.00 | 11.03 | 8.00 | 24.84 | 20.03 | 42.58 | 16.77 | 48.08 | 11.70 | 37.40 | 30.00 | 2.00 | 94.00 | 8.40 | 10.00 | 2.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | es | 5/5 | 0 | 0 | 0 | 13.80 | 8.00 | 34.40 | 5.00 | 41.00 | 13.64 | 14.00 | 29.62 | 23.67 | 49.97 | 19.01 | 55.85 | 13.33 | 29.80 | 25.00 | 0.00 | 73.00 | 7.60 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | pt | 5/5 | 0 | 0 | 0 | 70.00 | 32.00 | 167.20 | 5.00 | 183.00 | 65.62 | 37.00 | 85.93 | 48.77 | 180.03 | 19.64 | 195.46 | 63.72 | 197.40 | 64.00 | 35.00 | 658.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 31.27 | 8.00 | 127.70 | 3.00 | 183.00 | 47.86 | 14.00 | 46.79 | 23.67 | 141.48 | 16.77 | 195.46 | 47.20 | 88.20 | 43.00 | 0.00 | 658.00 | 8.67 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | en | 5/5 | 0 | 0 | 0 | 2.80 | 2.00 | 5.40 | 1.00 | 6.00 | 1.72 | 5.00 | 17.81 | 14.65 | 27.96 | 12.45 | 30.54 | 6.59 | 37.40 | 30.00 | 2.00 | 94.00 | 8.40 | 10.00 | 2.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | es | 5/5 | 0 | 0 | 0 | 3.80 | 3.00 | 6.80 | 1.00 | 7.00 | 2.32 | 8.00 | 18.40 | 19.81 | 22.60 | 11.50 | 22.94 | 4.05 | 29.80 | 25.00 | 0.00 | 73.00 | 7.60 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | pt | 5/5 | 0 | 0 | 0 | 3.80 | 3.00 | 6.00 | 1.00 | 6.00 | 1.94 | 6.00 | 18.03 | 16.51 | 22.65 | 13.92 | 22.94 | 3.55 | 197.40 | 64.00 | 35.00 | 658.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 3.47 | 3.00 | 6.30 | 1.00 | 7.00 | 2.06 | 6.00 | 18.08 | 16.51 | 25.22 | 11.50 | 30.54 | 4.92 | 88.20 | 43.00 | 0.00 | 658.00 | 8.67 | 10.00 | 0.00 | 10.00 |

## Repetição por consulta

| Solr | Parser | ID | Idioma | Consulta | QTime R1 | QTime R2 | Δ QTime | Redução % | HTTP R1 | HTTP R2 | Δ HTTP | Redução % | Encontrados R1 | Encontrados R2 | Retornados R1 | Retornados R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.11 | knn | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 1116.00 | 8.00 | -1108.00 | 99.28 | 1445.77 | 28.17 | -1417.60 | 98.05 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 574.00 | 11.00 | -563.00 | 98.08 | 998.49 | 42.17 | -956.32 | 95.78 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 93.00 | 15.00 | -78.00 | 83.87 | 300.71 | 45.59 | -255.12 | 84.84 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 502.00 | 7.00 | -495.00 | 98.61 | 741.75 | 32.42 | -709.33 | 95.63 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt03 | pt | ciência aberta | 220.00 | 1.00 | -219.00 | 99.55 | 295.19 | 28.57 | -266.62 | 90.32 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt03 | pt | ciência aberta | 33.00 | 2.00 | -31.00 | 93.94 | 117.65 | 27.38 | -90.27 | 76.73 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt04 | pt | alfabetização no ensino fundamental | 14.00 | 3.00 | -11.00 | 78.57 | 114.32 | 17.37 | -96.95 | 84.81 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt04 | pt | alfabetização no ensino fundamental | 294.00 | 3.00 | -291.00 | 98.98 | 375.79 | 17.28 | -358.51 | 95.40 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt05 | pt | restauração florestal no bioma amazônico | 234.00 | 3.00 | -231.00 | 98.72 | 309.29 | 18.65 | -290.64 | 93.97 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt05 | pt | restauração florestal no bioma amazônico | 33.00 | 4.00 | -29.00 | 87.88 | 332.57 | 19.57 | -312.99 | 94.11 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en01 | en | project-based learning in high school | 16.00 | 4.00 | -12.00 | 75.00 | 356.43 | 21.12 | -335.31 | 94.07 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en01 | en | project-based learning in high school | 63.00 | 3.00 | -60.00 | 95.24 | 136.63 | 18.46 | -118.17 | 86.49 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 133.00 | 5.00 | -128.00 | 96.24 | 190.86 | 19.47 | -171.39 | 89.80 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 21.00 | 6.00 | -15.00 | 71.43 | 89.47 | 52.72 | -36.75 | 41.08 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en03 | en | open science | 7.00 | 2.00 | -5.00 | 71.43 | 43.41 | 19.10 | -24.30 | 55.99 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en03 | en | open science | 75.00 | 1.00 | -74.00 | 98.67 | 154.96 | 14.73 | -140.23 | 90.49 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en04 | en | literacy in elementary education | 50.00 | 2.00 | -48.00 | 96.00 | 89.44 | 16.05 | -73.39 | 82.05 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en04 | en | literacy in elementary education | 8.00 | 3.00 | -5.00 | 62.50 | 46.75 | 17.77 | -28.99 | 62.00 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en05 | en | forest restoration in the Amazon biome | 11.00 | 3.00 | -8.00 | 72.73 | 48.94 | 18.32 | -30.62 | 62.57 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en05 | en | forest restoration in the Amazon biome | 51.00 | 3.00 | -48.00 | 94.12 | 108.28 | 16.75 | -91.53 | 84.53 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 49.00 | 5.00 | -44.00 | 89.80 | 83.69 | 23.55 | -60.14 | 71.86 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 15.00 | 6.00 | -9.00 | 60.00 | 62.86 | 25.67 | -37.19 | 59.16 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 12.00 | 6.00 | -6.00 | 50.00 | 54.06 | 24.67 | -29.39 | 54.37 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 30.00 | 6.00 | -24.00 | 80.00 | 75.80 | 23.97 | -51.82 | 68.37 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es03 | es | ciencia abierta | 24.00 | 1.00 | -23.00 | 95.83 | 45.41 | 13.55 | -31.86 | 70.16 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es03 | es | ciencia abierta | 6.00 | 1.00 | -5.00 | 83.33 | 31.41 | 15.57 | -15.85 | 50.45 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es04 | es | alfabetización en la educación primaria | 8.00 | 4.00 | -4.00 | 50.00 | 49.95 | 19.22 | -30.73 | 61.52 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es04 | es | alfabetización en la educación primaria | 23.00 | 3.00 | -20.00 | 86.96 | 53.68 | 17.76 | -35.92 | 66.91 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es05 | es | restauración forestal en el bioma amazónico | 17.00 | 3.00 | -14.00 | 82.35 | 38.00 | 18.63 | -19.36 | 50.96 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es05 | es | restauración forestal en el bioma amazónico | 9.00 | 4.00 | -5.00 | 55.56 | 31.99 | 19.89 | -12.10 | 37.83 | 50 | 50 | 10 | 10 |
| 9.11 | vectorSimilarity | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 32.00 | 6.00 | -26.00 | 81.25 | 48.77 | 21.49 | -27.27 | 55.93 | 44 | 44 | 10 | 10 |
| 10.1 | vectorSimilarity | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 25.00 | 8.00 | -17.00 | 68.00 | 45.98 | 25.53 | -20.45 | 44.47 | 37 | 37 | 10 | 10 |
| 10.1 | vectorSimilarity | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 14.00 | 6.00 | -8.00 | 57.14 | 35.03 | 24.83 | -10.20 | 29.13 | 71 | 71 | 10 | 10 |
| 9.11 | vectorSimilarity | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 26.00 | 6.00 | -20.00 | 76.92 | 47.43 | 22.94 | -24.49 | 51.63 | 64 | 64 | 10 | 10 |
| 9.11 | vectorSimilarity | pt03 | pt | ciência aberta | 183.00 | 1.00 | -182.00 | 99.45 | 195.46 | 13.92 | -181.54 | 92.88 | 186 | 186 | 10 | 10 |
| 10.1 | vectorSimilarity | pt03 | pt | ciência aberta | 35.00 | 2.00 | -33.00 | 94.29 | 47.39 | 14.96 | -32.43 | 68.44 | 191 | 191 | 10 | 10 |
| 10.1 | vectorSimilarity | pt04 | pt | alfabetização no ensino fundamental | 21.00 | 4.00 | -17.00 | 80.95 | 34.60 | 19.86 | -14.73 | 42.59 | 658 | 658 | 10 | 10 |
| 9.11 | vectorSimilarity | pt04 | pt | alfabetização no ensino fundamental | 104.00 | 3.00 | -101.00 | 97.12 | 118.35 | 15.28 | -103.07 | 87.09 | 658 | 658 | 10 | 10 |
| 9.11 | vectorSimilarity | pt05 | pt | restauração florestal no bioma amazônico | 5.00 | 3.00 | -2.00 | 40.00 | 19.64 | 16.51 | -3.14 | 15.97 | 35 | 35 | 10 | 10 |
| 10.1 | vectorSimilarity | pt05 | pt | restauração florestal no bioma amazônico | 7.00 | 4.00 | -3.00 | 42.86 | 22.13 | 18.66 | -3.47 | 15.67 | 30 | 30 | 10 | 10 |
| 10.1 | vectorSimilarity | en01 | en | project-based learning in high school | 5.00 | 4.00 | -1.00 | 20.00 | 19.77 | 18.24 | -1.53 | 7.74 | 0 | 0 | 0 | 0 |
| 9.11 | vectorSimilarity | en01 | en | project-based learning in high school | 5.00 | 2.00 | -3.00 | 60.00 | 18.73 | 14.65 | -4.08 | 21.80 | 2 | 2 | 2 | 2 |
| 9.11 | vectorSimilarity | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 32.00 | 6.00 | -26.00 | 81.25 | 48.08 | 30.54 | -17.54 | 36.49 | 94 | 94 | 10 | 10 |
| 10.1 | vectorSimilarity | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 13.00 | 8.00 | -5.00 | 38.46 | 32.39 | 29.86 | -2.53 | 7.81 | 101 | 101 | 10 | 10 |
| 10.1 | vectorSimilarity | en03 | en | open science | 4.00 | 1.00 | -3.00 | 75.00 | 18.55 | 13.10 | -5.45 | 29.37 | 37 | 37 | 10 | 10 |
| 9.11 | vectorSimilarity | en03 | en | open science | 3.00 | 1.00 | -2.00 | 66.67 | 16.77 | 12.45 | -4.32 | 25.79 | 30 | 30 | 10 | 10 |
| 9.11 | vectorSimilarity | en04 | en | literacy in elementary education | 5.00 | 2.00 | -3.00 | 60.00 | 20.58 | 13.77 | -6.81 | 33.09 | 48 | 48 | 10 | 10 |
| 10.1 | vectorSimilarity | en04 | en | literacy in elementary education | 6.00 | 3.00 | -3.00 | 50.00 | 23.00 | 17.31 | -5.69 | 24.72 | 56 | 56 | 10 | 10 |
| 10.1 | vectorSimilarity | en05 | en | forest restoration in the Amazon biome | 6.00 | 4.00 | -2.00 | 33.33 | 25.66 | 17.36 | -8.30 | 32.36 | 16 | 16 | 10 | 10 |
| 9.11 | vectorSimilarity | en05 | en | forest restoration in the Amazon biome | 5.00 | 3.00 | -2.00 | 40.00 | 20.03 | 17.66 | -2.38 | 11.87 | 13 | 13 | 10 | 10 |
| 9.11 | vectorSimilarity | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 7.00 | 7.00 | 0.00 | 0.00 | 23.08 | 22.94 | -0.14 | 0.61 | 0 | 0 | 0 | 0 |
| 10.1 | vectorSimilarity | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 7.00 | 6.00 | -1.00 | 14.29 | 23.55 | 24.46 | 0.92 | -3.89 | 0 | 0 | 0 | 0 |
| 10.1 | vectorSimilarity | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 9.00 | 7.00 | -2.00 | 22.22 | 27.16 | 25.04 | -2.11 | 7.78 | 35 | 35 | 10 | 10 |
| 9.11 | vectorSimilarity | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 8.00 | 6.00 | -2.00 | 25.00 | 26.47 | 21.25 | -5.22 | 19.72 | 25 | 25 | 10 | 10 |
| 9.11 | vectorSimilarity | es03 | es | ciencia abierta | 5.00 | 1.00 | -4.00 | 80.00 | 19.01 | 11.50 | -7.51 | 39.52 | 43 | 43 | 10 | 10 |
| 10.1 | vectorSimilarity | es03 | es | ciencia abierta | 4.00 | 1.00 | -3.00 | 75.00 | 18.02 | 13.47 | -4.56 | 25.28 | 37 | 37 | 10 | 10 |
| 10.1 | vectorSimilarity | es04 | es | alfabetización en la educación primaria | 7.00 | 3.00 | -4.00 | 57.14 | 23.22 | 18.88 | -4.34 | 18.69 | 80 | 80 | 10 | 10 |
| 9.11 | vectorSimilarity | es04 | es | alfabetización en la educación primaria | 8.00 | 2.00 | -6.00 | 75.00 | 23.67 | 16.51 | -7.16 | 30.25 | 73 | 73 | 10 | 10 |
| 9.11 | vectorSimilarity | es05 | es | restauración forestal en el bioma amazónico | 41.00 | 3.00 | -38.00 | 92.68 | 55.85 | 19.81 | -36.04 | 64.53 | 8 | 8 | 8 | 8 |
| 10.1 | vectorSimilarity | es05 | es | restauración forestal en el bioma amazónico | 16.00 | 4.00 | -12.00 | 75.00 | 35.09 | 19.30 | -15.79 | 45.00 | 7 | 7 | 7 | 7 |

## Casos mais lentos pelo QTime principal

| ID | Bloco | Solr | Parser | QTime principal | QTime auxiliar | HTTP | Encontrados |
|---|---|---|---|---|---|---|---|
| pt01 | A1 | 9.11 | knn | 1116 | 292 | 1445.767 | 50 |
| pt01 | A1 | 10.1 | knn | 574 | 369 | 998.486 | 50 |
| pt02 | A1 | 9.11 | knn | 502 | 191 | 741.751 | 50 |
| pt04 | A1 | 9.11 | knn | 294 | 47 | 375.794 | 50 |
| pt05 | A1 | 9.11 | knn | 234 | 56 | 309.287 | 50 |
| pt03 | A1 | 9.11 | knn | 220 | 58 | 295.185 | 50 |

Casos no começo dos primeiros blocos podem combinar carga do índice, JVM e a consulta em si. O QTime auxiliar distingue o custo adicional da ortografia. Métricas agregadas não atribuem causalidade.

## Comparações

- [Solr 9.11 vs. 10.1 com knn](01-knn-solr-comparison.md)
- [Solr 9.11 vs. 10.1 com vectorSimilarity](02-vector-similarity-solr-comparison.md)
- [knn vs. vectorSimilarity no Solr 9.11](03-solr-9.11-parser-comparison.md)
- [knn vs. vectorSimilarity no Solr 10.1](04-solr-10.1-parser-comparison.md)

## Gráficos

- [qtime_ms](../../charts/semantic/qtime_ms.svg)
- [http_ms](../../charts/semantic/http_ms.svg)
- [qtime_ms_idioma](../../charts/semantic/qtime_ms_idioma.svg)
- [http_ms_idioma](../../charts/semantic/http_ms_idioma.svg)
- [documentos](../../charts/semantic/documentos.svg)
- [volume_latencia](../../charts/semantic/volume_latencia.svg)
- [repeticao](../../charts/semantic/repeticao.svg)
- [consultas](../../charts/semantic/consultas.svg)
