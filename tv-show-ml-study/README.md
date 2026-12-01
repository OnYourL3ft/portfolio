# TV Show Machine Learning Study

**Course:** CS 432, Introduction to Machine Learning (Winter 2026), individual term project · **Language:** Python

A term-long analysis of TV show data, applying a different family of machine-learning methods each week to one question: **what separates highly rated, long-running shows from the rest?** The findings later fed into the ranking model in my [TV Show Finder](../tv-show-finder/) app.

The full written report, with charts and conclusions, is in [TV_Show_ML_Study_Report.pdf](TV_Show_ML_Study_Report.pdf).

## What the code does

1. **Data preparation.** Cleans and merges four datasets (TMDB, a primary TV show dataset, IMDB and Metacritic). It handles missing values, removes non-numeric entries such as `tbd`, converts types, and groups Metacritic season scores into show-level averages.
2. **Unsupervised learning.** K-Means with the number of clusters chosen by silhouette score and the elbow method, PCA down to three components with feature-loading analysis, and agglomerative (hierarchical) clustering with dendrograms.
3. **Regression.** Simple and multiple linear regression (for example, critic rating against user rating, and predicting the number of seasons) and logistic regression for binary outcomes.
4. **Classification.** Decision trees (show type and show longevity), Gaussian and Bernoulli Naive Bayes (with one-hot encoded genres, networks and languages), and SVMs comparing linear, polynomial and RBF kernels across cost values.
5. **Ensemble methods.** AdaBoost, random forest, and a stacking classifier combining Naive Bayes, SVM, random forest and k-nearest neighbors.

Each model is evaluated with train/test splits, accuracy scores and confusion-matrix heatmaps.

## How to run

The script expects its data files in a `data/` folder next to it:

| File | Where to get it |
|---|---|
| `TMDB.csv`, `Primary.csv`, `Metacritic.csv` | Copy from [`../tv-show-finder/Main_Program/`](../tv-show-finder/Main_Program/) |
| `IMDB.csv` | Not included in this repository (IMDB TV series dataset) |

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
python tv_show_ml_study.py
```

The script runs top to bottom, the way the course developed it week by week, and opens each chart in a window as it goes.
