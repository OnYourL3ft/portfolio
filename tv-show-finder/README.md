# TV Show Finder

**Course:** CS 361, Software Engineering I (Spring 2026) · **Language:** Python

A command-line app that helps users find TV shows to watch. Users filter by minimum critic rating and minimum user rating, and the app ranks the matching shows using a K-Means clustering model trained on show data merged from TMDB, Metacritic and a primary TV dataset.

## Highlights

- **Microservice architecture.** The main program starts separate services as their own processes and talks to them over ZeroMQ request/reply sockets with JSON payloads. The app uses services for sorting, limiting results, keyword search and formatting output tables.
- **Machine-learning ranking.** `MLRanking.py` scales six features (runtime, critic rating, seasons, episodes, user rating, vote count) and fits a K-Means model (k = 5, chosen by silhouette score), building on the analysis in my [TV Show ML Study](../tv-show-ml-study/).
- **Data handling.** `LoadData.py` loads and merges several CSV datasets, with error handling that exits cleanly if the data can't be loaded.
- **Iterative development.** The commit history shows the app being built feature by feature: UI, filters, results display, ML ranking, then microservice integration.

## Project structure

```
Main_Program/        the app: UI, data loading, filters, ML ranking, results, datasets
big_pool/            microservices from the course's shared microservice pool
small_pool/          microservices from the course's shared microservice pool
```

The course used a shared pool of microservices that students built for one another. Several services in `big_pool/` and `small_pool/` include their own README, tests and sequence diagrams.

## How to run

```bash
cd Main_Program
pip install -r requirements.txt pyzmq matplotlib
python UI.py
```

`UI.py` starts the microservices it needs automatically. On startup the app loads and models the TV show data, which can take a few seconds.
