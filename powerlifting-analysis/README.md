# Powerlifting Data Analysis

**Course:** CS 332, Introduction to Data Science (Fall 2025), final individual project · **Language:** Python

An end-to-end data science project on competitive powerlifting results: cleaning a large real-world dataset, exploring it visually, grouping lifters with unsupervised learning, and then training a classifier to predict a lifter's level.

The full written report, with charts and conclusions, is in [Powerlifting_Analysis_Report.pdf](Powerlifting_Analysis_Report.pdf).

## What the code does

1. **Cleaning.** Starts from about 2.5 million competition entries. Drops irrelevant columns, filters to raw (unequipped), drug-tested, non-elite lifters, removes missing values and failed lifts, and removes outliers found with before-and-after box plots.
2. **Exploration.** Bar charts and histograms for sex, equipment, testing status and country, plus min-max normalization.
3. **Clustering.** K-Means with k = 2, 3 and 4 on bodyweight, deadlift and age, shown as 3D scatter plots. It compares the k = 2 clusters against lifter sex and predicts the cluster for a hypothetical new lifter.
4. **Labeling.** Turns the k = 4 clusters into athlete levels (beginner, novice, intermediate, advanced) ranked by each cluster's average deadlift.
5. **Classification.** Trains a decision tree on those levels with a stratified train/test split, then evaluates it with a classification report, a confusion-matrix heatmap and a visualization of the tree.

## Data

The data comes from [OpenPowerlifting](https://www.openpowerlifting.org/), a public database of powerlifting meet results.

- `data/PowerliftData1_sample.csv` is a random sample of 20,000 rows from the original 464 MB file, which is too large for GitHub. Athlete names are replaced with placeholders. The first half of the script (cleaning, exploration and the before-and-after comparisons) runs on this sample.
- The second dataset (`X_test.csv`), used for the clustering and classification stages, isn't included yet. To run those stages, put it in `data/`. The report shows their full results.

## How to run

```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python powerlifting_analysis.py
```
