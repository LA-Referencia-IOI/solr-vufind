# Busca híbrida

120/120 buscas bem-sucedidas, 0 timeouts e 240 chamadas HTTP.

| Solr | Parser | Rodada | Idioma | OK | Falhas | Timeouts | Parciais | QTime média | P50 | P95 | Mín. | Máx. | DP | QTime soma P50 | HTTP média | HTTP P50 | HTTP P95 | HTTP mín. | HTTP máx. | HTTP DP | numFound média | numFound P50 | numFound mín. | numFound máx. | Retornados média | Retornados P50 | Retornados mín. | Retornados máx. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 10.1 | knn | 1 | en | 5/5 | 0 | 0 | 0 | 36.80 | 36.00 | 44.80 | 27.00 | 46.00 | 6.24 | 49.00 | 59.62 | 60.92 | 72.72 | 40.98 | 73.20 | 11.96 | 1403.00 | 132.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | es | 5/5 | 0 | 0 | 0 | 41.80 | 37.00 | 57.20 | 30.00 | 58.00 | 11.94 | 46.00 | 64.89 | 57.57 | 84.90 | 49.91 | 88.16 | 13.64 | 60.80 | 50.00 | 50.00 | 104.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | pt | 5/5 | 0 | 0 | 0 | 66.00 | 33.00 | 160.60 | 25.00 | 188.00 | 61.59 | 38.00 | 82.68 | 48.39 | 180.41 | 40.85 | 208.06 | 63.46 | 481.80 | 50.00 | 50.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 48.20 | 36.00 | 97.00 | 25.00 | 188.00 | 38.57 | 46.00 | 69.06 | 57.57 | 124.13 | 40.85 | 208.06 | 39.36 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | en | 5/5 | 0 | 0 | 0 | 13.00 | 12.00 | 18.40 | 7.00 | 19.00 | 4.15 | 16.00 | 28.99 | 27.97 | 37.45 | 19.50 | 38.17 | 6.70 | 1403.00 | 132.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | es | 5/5 | 0 | 0 | 0 | 12.20 | 11.00 | 15.00 | 9.00 | 15.00 | 2.40 | 16.00 | 27.92 | 28.11 | 32.68 | 21.54 | 32.94 | 4.15 | 60.80 | 50.00 | 50.00 | 104.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | pt | 5/5 | 0 | 0 | 0 | 13.80 | 13.00 | 15.80 | 12.00 | 16.00 | 1.47 | 20.00 | 32.00 | 31.94 | 36.63 | 26.51 | 36.65 | 4.15 | 481.80 | 50.00 | 50.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 13.00 | 13.00 | 16.90 | 7.00 | 19.00 | 2.97 | 16.00 | 29.64 | 28.34 | 37.11 | 19.50 | 38.17 | 5.43 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | en | 5/5 | 0 | 0 | 0 | 21.80 | 15.00 | 36.60 | 13.00 | 39.00 | 9.93 | 19.00 | 47.28 | 39.15 | 76.54 | 29.65 | 82.62 | 19.29 | 1406.40 | 132.00 | 16.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | es | 5/5 | 0 | 0 | 0 | 13.60 | 12.00 | 19.20 | 9.00 | 20.00 | 3.93 | 21.00 | 38.87 | 36.83 | 60.66 | 26.06 | 66.02 | 14.60 | 45.20 | 35.00 | 0.00 | 104.00 | 7.40 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | pt | 5/5 | 0 | 0 | 0 | 12.00 | 13.00 | 13.80 | 8.00 | 14.00 | 2.10 | 18.00 | 28.26 | 28.90 | 32.30 | 21.62 | 33.13 | 3.71 | 507.00 | 71.00 | 30.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 15.80 | 13.00 | 30.60 | 8.00 | 39.00 | 7.61 | 19.00 | 38.13 | 32.77 | 71.00 | 21.62 | 82.62 | 16.13 | 652.87 | 80.00 | 0.00 | 6477.00 | 9.13 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | en | 5/5 | 0 | 0 | 0 | 12.00 | 12.00 | 15.60 | 8.00 | 16.00 | 2.83 | 16.00 | 26.90 | 25.25 | 32.54 | 21.75 | 33.16 | 4.14 | 1406.40 | 132.00 | 16.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | es | 5/5 | 0 | 0 | 0 | 10.60 | 10.00 | 14.00 | 9.00 | 15.00 | 2.24 | 16.00 | 25.80 | 25.94 | 30.03 | 21.25 | 31.00 | 3.13 | 45.20 | 35.00 | 0.00 | 104.00 | 7.40 | 10.00 | 0.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | pt | 5/5 | 0 | 0 | 0 | 12.40 | 12.00 | 14.60 | 10.00 | 15.00 | 1.62 | 17.00 | 27.49 | 27.88 | 30.74 | 22.05 | 31.24 | 3.01 | 507.00 | 71.00 | 30.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 10.1 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 11.67 | 12.00 | 15.30 | 8.00 | 16.00 | 2.41 | 16.00 | 26.73 | 26.12 | 31.81 | 21.25 | 33.16 | 3.53 | 652.87 | 80.00 | 0.00 | 6477.00 | 9.13 | 10.00 | 0.00 | 10.00 |
| 9.11 | knn | 1 | en | 5/5 | 0 | 0 | 0 | 37.40 | 33.00 | 51.00 | 23.00 | 52.00 | 10.59 | 36.00 | 51.84 | 50.12 | 65.69 | 34.53 | 66.71 | 11.41 | 1403.00 | 132.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | es | 5/5 | 0 | 0 | 0 | 36.20 | 32.00 | 59.60 | 24.00 | 66.00 | 15.39 | 39.00 | 56.40 | 53.70 | 81.16 | 38.46 | 87.86 | 16.73 | 60.80 | 50.00 | 50.00 | 104.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | pt | 5/5 | 0 | 0 | 0 | 69.40 | 36.00 | 159.20 | 23.00 | 180.00 | 58.21 | 39.00 | 86.73 | 49.08 | 185.50 | 35.76 | 208.11 | 64.04 | 481.80 | 50.00 | 50.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 1 | todos | 15/15 | 0 | 0 | 0 | 47.67 | 33.00 | 107.20 | 23.00 | 180.00 | 38.50 | 39.00 | 64.99 | 50.12 | 128.97 | 34.53 | 208.11 | 41.75 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | en | 5/5 | 0 | 0 | 0 | 14.40 | 16.00 | 17.80 | 9.00 | 18.00 | 3.38 | 20.00 | 27.90 | 31.12 | 32.34 | 20.49 | 32.53 | 4.85 | 1403.00 | 132.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | es | 5/5 | 0 | 0 | 0 | 11.80 | 10.00 | 17.00 | 8.00 | 18.00 | 3.49 | 14.00 | 27.80 | 25.36 | 35.52 | 19.58 | 35.90 | 6.18 | 60.80 | 50.00 | 50.00 | 104.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | pt | 5/5 | 0 | 0 | 0 | 13.60 | 15.00 | 15.80 | 11.00 | 16.00 | 2.15 | 20.00 | 28.34 | 29.42 | 32.49 | 23.11 | 33.00 | 3.51 | 481.80 | 50.00 | 50.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | knn | 2 | todos | 15/15 | 0 | 0 | 0 | 13.27 | 13.00 | 18.00 | 8.00 | 18.00 | 3.26 | 20.00 | 28.01 | 29.42 | 34.57 | 19.58 | 35.90 | 4.97 | 648.53 | 50.00 | 50.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | en | 5/5 | 0 | 0 | 0 | 14.40 | 16.00 | 20.40 | 8.00 | 21.00 | 5.08 | 19.00 | 31.45 | 29.36 | 44.42 | 20.28 | 45.54 | 9.87 | 1404.40 | 132.00 | 13.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | es | 5/5 | 0 | 0 | 0 | 10.60 | 11.00 | 13.40 | 8.00 | 14.00 | 2.06 | 19.00 | 32.28 | 29.81 | 39.79 | 25.78 | 40.57 | 5.48 | 42.00 | 25.00 | 0.00 | 104.00 | 7.60 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | pt | 5/5 | 0 | 0 | 0 | 12.60 | 12.00 | 15.80 | 10.00 | 16.00 | 2.50 | 15.00 | 27.04 | 25.96 | 33.06 | 21.67 | 33.27 | 4.91 | 507.00 | 64.00 | 35.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 1 | todos | 15/15 | 0 | 0 | 0 | 12.53 | 11.00 | 18.90 | 8.00 | 21.00 | 3.81 | 19.00 | 30.26 | 29.36 | 42.06 | 20.28 | 45.54 | 7.47 | 651.13 | 73.00 | 0.00 | 6477.00 | 9.20 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | en | 5/5 | 0 | 0 | 0 | 10.00 | 9.00 | 13.40 | 7.00 | 14.00 | 2.37 | 12.00 | 22.73 | 22.41 | 28.31 | 18.07 | 29.19 | 4.00 | 1404.40 | 132.00 | 13.00 | 6477.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | es | 5/5 | 0 | 0 | 0 | 9.60 | 9.00 | 13.20 | 7.00 | 14.00 | 2.42 | 13.00 | 22.12 | 21.62 | 27.34 | 17.65 | 28.72 | 3.62 | 42.00 | 25.00 | 0.00 | 104.00 | 7.60 | 10.00 | 0.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | pt | 5/5 | 0 | 0 | 0 | 10.40 | 11.00 | 12.60 | 7.00 | 13.00 | 1.96 | 14.00 | 24.80 | 25.19 | 28.09 | 19.18 | 28.62 | 3.09 | 507.00 | 64.00 | 35.00 | 1734.00 | 10.00 | 10.00 | 10.00 | 10.00 |
| 9.11 | vectorSimilarity | 2 | todos | 15/15 | 0 | 0 | 0 | 10.00 | 10.00 | 14.00 | 7.00 | 14.00 | 2.28 | 13.00 | 23.22 | 22.41 | 28.86 | 17.65 | 29.19 | 3.77 | 651.13 | 73.00 | 0.00 | 6477.00 | 9.20 | 10.00 | 0.00 | 10.00 |

## Repetição por consulta

| Solr | Parser | ID | Idioma | Consulta | QTime R1 | QTime R2 | Δ QTime | Redução % | HTTP R1 | HTTP R2 | Δ HTTP | Redução % | Encontrados R1 | Encontrados R2 | Retornados R1 | Retornados R2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9.11 | knn | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 180.00 | 15.00 | -165.00 | 91.67 | 208.11 | 29.42 | -178.69 | 85.86 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 188.00 | 15.00 | -173.00 | 92.02 | 208.06 | 36.57 | -171.49 | 82.42 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 51.00 | 16.00 | -35.00 | 68.63 | 69.78 | 36.65 | -33.13 | 47.47 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 76.00 | 15.00 | -61.00 | 80.26 | 95.05 | 33.00 | -62.05 | 65.28 | 50 | 50 | 10 | 10 |
| 9.11 | knn | pt03 | pt | ciência aberta | 32.00 | 11.00 | -21.00 | 65.62 | 45.64 | 25.72 | -19.92 | 43.65 | 1734 | 1734 | 10 | 10 |
| 10.1 | knn | pt03 | pt | ciência aberta | 33.00 | 13.00 | -20.00 | 60.61 | 46.32 | 28.34 | -17.98 | 38.81 | 1734 | 1734 | 10 | 10 |
| 10.1 | knn | pt04 | pt | alfabetização no ensino fundamental | 33.00 | 12.00 | -21.00 | 63.64 | 48.39 | 26.51 | -21.88 | 45.21 | 525 | 525 | 10 | 10 |
| 9.11 | knn | pt04 | pt | alfabetização no ensino fundamental | 36.00 | 11.00 | -25.00 | 69.44 | 49.08 | 23.11 | -25.97 | 52.91 | 525 | 525 | 10 | 10 |
| 9.11 | knn | pt05 | pt | restauração florestal no bioma amazônico | 23.00 | 16.00 | -7.00 | 30.43 | 35.76 | 30.45 | -5.31 | 14.85 | 50 | 50 | 10 | 10 |
| 10.1 | knn | pt05 | pt | restauração florestal no bioma amazônico | 25.00 | 13.00 | -12.00 | 48.00 | 40.85 | 31.94 | -8.91 | 21.81 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en01 | en | project-based learning in high school | 40.00 | 19.00 | -21.00 | 52.50 | 60.92 | 38.17 | -22.75 | 37.35 | 132 | 132 | 10 | 10 |
| 9.11 | knn | en01 | en | project-based learning in high school | 47.00 | 18.00 | -29.00 | 61.70 | 61.60 | 32.53 | -29.07 | 47.19 | 132 | 132 | 10 | 10 |
| 9.11 | knn | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 52.00 | 16.00 | -36.00 | 69.23 | 66.71 | 31.60 | -35.11 | 52.63 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 46.00 | 16.00 | -30.00 | 65.22 | 73.20 | 34.57 | -38.62 | 52.77 | 50 | 50 | 10 | 10 |
| 10.1 | knn | en03 | en | open science | 27.00 | 7.00 | -20.00 | 74.07 | 40.98 | 19.50 | -21.48 | 52.41 | 6477 | 6477 | 10 | 10 |
| 9.11 | knn | en03 | en | open science | 23.00 | 9.00 | -14.00 | 60.87 | 34.53 | 20.49 | -14.04 | 40.66 | 6477 | 6477 | 10 | 10 |
| 9.11 | knn | en04 | en | literacy in elementary education | 33.00 | 12.00 | -21.00 | 63.64 | 46.24 | 23.74 | -22.51 | 48.67 | 306 | 306 | 10 | 10 |
| 10.1 | knn | en04 | en | literacy in elementary education | 36.00 | 12.00 | -24.00 | 66.67 | 52.16 | 27.97 | -24.19 | 46.38 | 306 | 306 | 10 | 10 |
| 10.1 | knn | en05 | en | forest restoration in the Amazon biome | 35.00 | 11.00 | -24.00 | 68.57 | 70.83 | 24.72 | -46.11 | 65.10 | 50 | 50 | 10 | 10 |
| 9.11 | knn | en05 | en | forest restoration in the Amazon biome | 32.00 | 17.00 | -15.00 | 46.88 | 50.12 | 31.12 | -19.00 | 37.91 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 32.00 | 18.00 | -14.00 | 43.75 | 54.36 | 34.01 | -20.35 | 37.44 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 54.00 | 15.00 | -39.00 | 72.22 | 88.16 | 31.64 | -56.52 | 64.11 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 30.00 | 15.00 | -15.00 | 50.00 | 56.99 | 32.94 | -24.05 | 42.20 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 66.00 | 13.00 | -53.00 | 80.30 | 87.86 | 35.90 | -51.96 | 59.14 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es03 | es | ciencia abierta | 25.00 | 8.00 | -17.00 | 68.00 | 38.46 | 19.58 | -18.88 | 49.09 | 104 | 104 | 10 | 10 |
| 10.1 | knn | es03 | es | ciencia abierta | 58.00 | 9.00 | -49.00 | 84.48 | 71.84 | 21.54 | -50.30 | 70.02 | 104 | 104 | 10 | 10 |
| 10.1 | knn | es04 | es | alfabetización en la educación primaria | 37.00 | 11.00 | -26.00 | 70.27 | 57.57 | 25.38 | -32.19 | 55.91 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es04 | es | alfabetización en la educación primaria | 34.00 | 10.00 | -24.00 | 70.59 | 53.70 | 24.17 | -29.54 | 55.00 | 50 | 50 | 10 | 10 |
| 9.11 | knn | es05 | es | restauración forestal en el bioma amazónico | 24.00 | 10.00 | -14.00 | 58.33 | 47.65 | 25.36 | -22.29 | 46.78 | 50 | 50 | 10 | 10 |
| 10.1 | knn | es05 | es | restauración forestal en el bioma amazónico | 30.00 | 11.00 | -19.00 | 63.33 | 49.91 | 28.11 | -21.80 | 43.67 | 50 | 50 | 10 | 10 |
| 9.11 | vectorSimilarity | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 15.00 | 11.00 | -4.00 | 26.67 | 33.27 | 25.07 | -8.20 | 24.64 | 44 | 44 | 10 | 10 |
| 10.1 | vectorSimilarity | pt01 | pt | aprendizagem baseada em projetos no ensino médio | 13.00 | 12.00 | -1.00 | 7.69 | 28.69 | 27.54 | -1.14 | 3.99 | 42 | 42 | 10 | 10 |
| 10.1 | vectorSimilarity | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 13.00 | 12.00 | -1.00 | 7.69 | 33.13 | 27.88 | -5.26 | 15.86 | 71 | 71 | 10 | 10 |
| 9.11 | vectorSimilarity | pt02 | pt | habitação social e segregação urbana nas metrópoles brasileiras | 16.00 | 13.00 | -3.00 | 18.75 | 32.24 | 28.62 | -3.62 | 11.23 | 64 | 64 | 10 | 10 |
| 9.11 | vectorSimilarity | pt03 | pt | ciência aberta | 10.00 | 7.00 | -3.00 | 30.00 | 21.67 | 19.18 | -2.49 | 11.51 | 1734 | 1734 | 10 | 10 |
| 10.1 | vectorSimilarity | pt03 | pt | ciência aberta | 8.00 | 10.00 | 2.00 | -25.00 | 21.62 | 22.05 | 0.43 | -1.97 | 1734 | 1734 | 10 | 10 |
| 10.1 | vectorSimilarity | pt04 | pt | alfabetização no ensino fundamental | 14.00 | 13.00 | -1.00 | 7.14 | 28.94 | 28.76 | -0.18 | 0.64 | 658 | 658 | 10 | 10 |
| 9.11 | vectorSimilarity | pt04 | pt | alfabetização no ensino fundamental | 10.00 | 11.00 | 1.00 | -10.00 | 22.08 | 25.19 | 3.11 | -14.07 | 658 | 658 | 10 | 10 |
| 9.11 | vectorSimilarity | pt05 | pt | restauração florestal no bioma amazônico | 12.00 | 10.00 | -2.00 | 16.67 | 25.96 | 25.95 | -0.01 | 0.02 | 35 | 35 | 10 | 10 |
| 10.1 | vectorSimilarity | pt05 | pt | restauração florestal no bioma amazônico | 12.00 | 15.00 | 3.00 | -25.00 | 28.90 | 31.24 | 2.34 | -8.09 | 30 | 30 | 10 | 10 |
| 10.1 | vectorSimilarity | en01 | en | project-based learning in high school | 15.00 | 14.00 | -1.00 | 6.67 | 29.65 | 30.07 | 0.42 | -1.41 | 132 | 132 | 10 | 10 |
| 9.11 | vectorSimilarity | en01 | en | project-based learning in high school | 21.00 | 11.00 | -10.00 | 47.62 | 39.94 | 24.77 | -15.17 | 37.99 | 132 | 132 | 10 | 10 |
| 9.11 | vectorSimilarity | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 18.00 | 14.00 | -4.00 | 22.22 | 45.54 | 29.19 | -16.35 | 35.90 | 94 | 94 | 10 | 10 |
| 10.1 | vectorSimilarity | en02 | en | social housing and urban segregation in Brazilian metropolitan areas | 39.00 | 16.00 | -23.00 | 58.97 | 82.62 | 33.16 | -49.46 | 59.86 | 101 | 101 | 10 | 10 |
| 10.1 | vectorSimilarity | en03 | en | open science | 15.00 | 8.00 | -7.00 | 46.67 | 39.15 | 21.75 | -17.40 | 44.45 | 6477 | 6477 | 10 | 10 |
| 9.11 | vectorSimilarity | en03 | en | open science | 8.00 | 7.00 | -1.00 | 12.50 | 20.28 | 18.07 | -2.22 | 10.94 | 6477 | 6477 | 10 | 10 |
| 9.11 | vectorSimilarity | en04 | en | literacy in elementary education | 9.00 | 9.00 | 0.00 | 0.00 | 22.12 | 19.20 | -2.91 | 13.18 | 306 | 306 | 10 | 10 |
| 10.1 | vectorSimilarity | en04 | en | literacy in elementary education | 13.00 | 10.00 | -3.00 | 23.08 | 32.77 | 24.25 | -8.53 | 26.02 | 306 | 306 | 10 | 10 |
| 10.1 | vectorSimilarity | en05 | en | forest restoration in the Amazon biome | 27.00 | 12.00 | -15.00 | 55.56 | 52.19 | 25.25 | -26.94 | 51.62 | 16 | 16 | 10 | 10 |
| 9.11 | vectorSimilarity | en05 | en | forest restoration in the Amazon biome | 16.00 | 9.00 | -7.00 | 43.75 | 29.36 | 22.41 | -6.95 | 23.68 | 13 | 13 | 10 | 10 |
| 9.11 | vectorSimilarity | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 9.00 | 8.00 | -1.00 | 11.11 | 28.55 | 20.82 | -7.74 | 27.10 | 0 | 0 | 0 | 0 |
| 10.1 | vectorSimilarity | es01 | es | aprendizaje basado en proyectos en la educación secundaria | 12.00 | 9.00 | -3.00 | 25.00 | 39.23 | 25.94 | -13.29 | 33.87 | 0 | 0 | 0 | 0 |
| 10.1 | vectorSimilarity | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 20.00 | 15.00 | -5.00 | 25.00 | 66.02 | 31.00 | -35.01 | 53.04 | 35 | 35 | 10 | 10 |
| 9.11 | vectorSimilarity | es02 | es | vivienda social y segregación urbana en las metrópolis brasileñas | 14.00 | 14.00 | 0.00 | 0.00 | 36.68 | 28.72 | -7.96 | 21.70 | 25 | 25 | 10 | 10 |
| 9.11 | vectorSimilarity | es03 | es | ciencia abierta | 8.00 | 7.00 | -1.00 | 12.50 | 40.57 | 17.65 | -22.92 | 56.50 | 104 | 104 | 10 | 10 |
| 10.1 | vectorSimilarity | es03 | es | ciencia abierta | 9.00 | 10.00 | 1.00 | -11.11 | 26.20 | 21.25 | -4.95 | 18.88 | 104 | 104 | 10 | 10 |
| 10.1 | vectorSimilarity | es04 | es | alfabetización en la educación primaria | 11.00 | 9.00 | -2.00 | 18.18 | 26.06 | 26.12 | 0.06 | -0.24 | 80 | 80 | 10 | 10 |
| 9.11 | vectorSimilarity | es04 | es | alfabetización en la educación primaria | 11.00 | 10.00 | -1.00 | 9.09 | 25.78 | 21.81 | -3.97 | 15.41 | 73 | 73 | 10 | 10 |
| 9.11 | vectorSimilarity | es05 | es | restauración forestal en el bioma amazónico | 11.00 | 9.00 | -2.00 | 18.18 | 29.81 | 21.62 | -8.20 | 27.49 | 8 | 8 | 8 | 8 |
| 10.1 | vectorSimilarity | es05 | es | restauración forestal en el bioma amazónico | 16.00 | 10.00 | -6.00 | 37.50 | 36.83 | 24.68 | -12.15 | 32.98 | 7 | 7 | 7 | 7 |

## Casos mais lentos pelo QTime principal

| ID | Bloco | Solr | Parser | QTime principal | QTime auxiliar | HTTP | Encontrados |
|---|---|---|---|---|---|---|---|
| pt01 | B1 | 10.1 | knn | 188 | 8 | 208.062 | 50 |
| pt01 | B1 | 9.11 | knn | 180 | 13 | 208.109 | 50 |
| pt02 | B1 | 9.11 | knn | 76 | 8 | 95.049 | 50 |
| es02 | B1 | 9.11 | knn | 66 | 7 | 87.858 | 50 |
| es03 | B1 | 10.1 | knn | 58 | 2 | 71.84 | 104 |
| es01 | B1 | 10.1 | knn | 54 | 21 | 88.159 | 50 |

Casos no começo dos primeiros blocos podem combinar carga do índice, JVM e a consulta em si. O QTime auxiliar distingue o custo adicional da ortografia. Métricas agregadas não atribuem causalidade.

## Comparações

- [Solr 9.11 vs. 10.1 com knn](01-knn-solr-comparison.md)
- [Solr 9.11 vs. 10.1 com vectorSimilarity](02-vector-similarity-solr-comparison.md)
- [knn vs. vectorSimilarity no Solr 9.11](03-solr-9.11-parser-comparison.md)
- [knn vs. vectorSimilarity no Solr 10.1](04-solr-10.1-parser-comparison.md)

## Gráficos

- [qtime_ms](../../charts/hybrid/qtime_ms.svg)
- [http_ms](../../charts/hybrid/http_ms.svg)
- [qtime_ms_idioma](../../charts/hybrid/qtime_ms_idioma.svg)
- [http_ms_idioma](../../charts/hybrid/http_ms_idioma.svg)
- [documentos](../../charts/hybrid/documentos.svg)
- [volume_latencia](../../charts/hybrid/volume_latencia.svg)
- [repeticao](../../charts/hybrid/repeticao.svg)
- [consultas](../../charts/hybrid/consultas.svg)
