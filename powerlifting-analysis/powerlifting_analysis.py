# Brandon Smith
# CS 332
# Fall 2025
# Module 10 Final Individual Project - Conclusion

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from mpl_toolkits.mplot3d import Axes3D
from sklearn.cluster import KMeans
import numpy as np
from sklearn import tree
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns
import os

# data files live in the data/ folder next to this script
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')


# ---------------------------------
# Process first dataset
# ---------------------------------


# variable to hold absolute file path for dataset 1
# full dataset (~464 MB) is not included; see README. A 20,000-row sample is used by default.
filepath = os.path.join(DATA_DIR, 'PowerliftData1_sample.csv')


# initalize dataframe and read CSV into dataframe
PL_data = pd.read_csv(filepath)


# set console display options for dataframe
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 400)
pd.set_option('display.max_columns', 20)
pd.set_option('display.max_rows', 40)
pd.set_option('display.min_rows', 25)

# print number of rows and columns for each dataframe
print(PL_data.shape)
print('Uncleaned Dataset 1\n', PL_data)
print()
print('Data types in uncleaned dataset\n', PL_data.dtypes, '\n')

# get rid of columns that do not serve purpose of data analysis for this project
drop_cols = ['Name', 'Event', 'AgeClass', 'BirthYearClass', 'WeightClassKg', 'Squat1Kg', 'Squat2Kg', 'Squat3Kg', 'Squat4Kg', 'Bench1Kg', 'Bench2Kg',
'Bench3Kg', 'Bench4Kg', 'Deadlift1Kg', 'Deadlift2Kg', 'Deadlift3Kg', 'Deadlift4Kg', 'TotalKg', 'Place', 'Dots', 
'Wilks', 'Glossbrenner', 'Goodlift', 'State', 'Federation', 'ParentFederation', 'Date', 'MeetCountry', 'MeetState',
'MeetTown', 'MeetName']

PL_data.drop(columns=drop_cols, inplace=True)

print('Dataset 1 with dropped columns. \n', PL_data)
print(PL_data.shape)
print('Data types of remaining columns for Dataset 1. \n', PL_data.dtypes)

# convert data types of columns to categorical
PL_data['Sex'] = PL_data['Sex'].astype('category')
PL_data['Equipment'] = PL_data['Equipment'].astype('category')
PL_data['Division'] = PL_data['Division'].astype('category')
PL_data['Tested'] = PL_data['Tested'].astype('category')
PL_data['Country'] = PL_data['Country'].astype('category')
print('Columns converted to categorical data types\n', PL_data.dtypes)


# drop any rows where Equipment != Raw
PL_data = PL_data.query("Equipment == 'Raw'")

# drop any rows with Elite or Pro lifters in 'Division'
PL_data = PL_data[~PL_data['Division'].str.contains('Elite|Pro', na=False)]
PL_data = PL_data[PL_data['Tested'] == 'Yes']
PL_data = PL_data[PL_data['Equipment'] == 'Raw']

print()
print('Dataset 1 filtered for Raw, Tested, and Non Elite or Pro status.\n', PL_data)
print()


# count and report missing data
print('Missing data by column.\n', PL_data.isna().sum())


# drop any rows with empty cells
PL_data.dropna(inplace=True)
print('After empty cells dropped\n', PL_data.shape)

# count and report missing data after dropping entries with NaN, None, empty cells
print('Missing data by column after cleaning.\n', PL_data.isna().sum())

# after data cleaning dropping empty cells. 
print('Dataset cleaned of missing values\n', PL_data)

PL_data.to_csv(os.path.join(DATA_DIR, 'cleaned.csv'))

# save copy to make comparison box plots later
PL_data_before = PL_data.copy()

# create box plots for Age, Bodyweight, and lifts to identify outliers
for col in ['Best3SquatKg', 'Best3BenchKg', 'Best3DeadliftKg', 'BodyweightKg']:
    plt.figure(figsize=(6, 4))
    plt.boxplot(PL_data[col].dropna())
    plt.title(f'Box Plot of {col}')
    plt.ylabel('Weight in Kg')
    plt.show()

plt.figure(figsize=(6, 4))
plt.boxplot(PL_data['Age'].dropna())
plt.title('Box Plot of Age')
plt.ylabel('Years')
plt.show()

# drop any rows where the lifted weight is negative (failed attempt)
PL_data = PL_data[
    (PL_data['Best3SquatKg'] >= 0) & 
    (PL_data['Best3BenchKg'] >= 0) & 
    (PL_data['Best3DeadliftKg'] >= 0)
]

# drop any age above 60 and any weight below 20kg
# Remove rows with bodyweight below 20kg
PL_data = PL_data[PL_data['BodyweightKg'] >= 35]

# remove rows with age above 60
PL_data = PL_data[PL_data['Age'] <= 60]

# display pre and post cleaning box plots side by side
columns_to_compare = ['Best3SquatKg', 'Best3BenchKg', 'Best3DeadliftKg', 'BodyweightKg', 'Age']

for col in columns_to_compare:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # before cleaning
    ax1.boxplot(PL_data_before[col].dropna())
    ax1.set_title(f'{col} - Before Cleaning')
    ax1.set_ylabel('Weight in Kg' if col != 'Age' else 'Years')
    
    # after cleaning
    ax2.boxplot(PL_data[col].dropna())
    ax2.set_title(f'{col} - After Cleaning')
    ax2.set_ylabel('Weight in Kg' if col != 'Age' else 'Years')
    
    plt.tight_layout()
    plt.show()
    
# create bar charts for Sex, Equipment, Age. Histogram for country. 

# bar chart for Sex
plt.figure(figsize=(8, 5))
PL_data['Sex'].value_counts().plot(kind='bar')
plt.title('Distribution of Sex')
plt.xlabel('Sex')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# bar chart for Equipment
# Remove unused categories from the categorical dtype
PL_data['Equipment'] = PL_data['Equipment'].cat.remove_unused_categories()
plt.figure(figsize=(8, 5))
PL_data['Equipment'].value_counts().plot(kind='bar')
plt.title('Distribution of Equipment')
plt.xlabel('Equipment')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# bar chart for Tested
plt.figure(figsize=(8, 5))
PL_data['Tested'].value_counts().plot(kind='bar')
plt.title('Distribution of Tested')
plt.xlabel('Tested')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# histogram for Country
plt.figure(figsize=(12, 6))
country_counts = PL_data['Country'].value_counts().head(20)  # Top 20 countries
country_counts.plot(kind='bar')
plt.title('Distribution of Top 20 Countries')
plt.xlabel('Country')
plt.ylabel('Count')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# show side by side comparison of Sex before and after Mx cleaning

PL_data_before_mx = PL_data.copy()

# remove rows where Sex == 'Mx'
PL_data = PL_data[PL_data['Sex'] != 'Mx']

# remove unused categories from the categorical dtype
PL_data['Sex'] = PL_data['Sex'].cat.remove_unused_categories()

# side by side comparison of plots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# before removing Mx
PL_data_before_mx['Sex'].value_counts().plot(kind='bar', ax=ax1)
ax1.set_title('Distribution of Sex - Before Removing Mx')
ax1.set_xlabel('Sex')
ax1.set_ylabel('Count')
ax1.tick_params(axis='x', rotation=0)

# after removing Mx
PL_data['Sex'].value_counts().plot(kind='bar', ax=ax2)
ax2.set_title('Distribution of Sex - After Removing Mx')
ax2.set_xlabel('Sex')
ax2.set_ylabel('Count')
ax2.tick_params(axis='x', rotation=0)

plt.tight_layout()
plt.show()

# print counts for verification
print(f"Before: {PL_data_before_mx.shape[0]} rows")
print(f"After: {PL_data.shape[0]} rows")
print(f"Removed: {PL_data_before_mx.shape[0] - PL_data.shape[0]} rows with Sex='Mx'")

# ----------------------------------------------
# Process second dataset
# ----------------------------------------------

filepath2 = os.path.join(DATA_DIR, 'X_test.csv')

PL_data_2 = pd.read_csv(filepath2)
print('Dataset 2 before cleaning \n', PL_data_2)


print(PL_data_2.shape)
print('Data types of unclean dataset 2\n', PL_data_2.dtypes)
print()

# change datatypes to category for Sex and Equipment
PL_data_2['Sex'] = PL_data_2['Sex'].astype('category')
PL_data_2['Equipment'] = PL_data_2['Equipment'].astype('category')
PL_data_2['playerId'] = PL_data_2['playerId'].astype('category')
PL_data_2['Name'] = PL_data_2['Name'].astype('category')

print('Data types of converted dataset 2\n', PL_data_2.dtypes)


print()
print('Missing data by column.\n', PL_data_2.isna().sum())
print()


# drop any rows with empty cells
PL_data_2.dropna(inplace=True)
print('After empty cells dropped\n', PL_data_2.shape)
print()

# count and report missing data after dropping entries with NaN, None, empty cells
print('Missing data by column after cleaning.\n', PL_data_2.isna().sum())
print()

# remove Name and playerId from dataset 2. Only include entries whose Equipment value == 'Raw'
PL_data_2.drop(columns='Name', inplace=True)
PL_data_2.drop(columns='playerId', inplace=True)
PL_data_2 = PL_data_2[PL_data_2['Equipment'] == 'Raw']

print('Dataset 2 after removing Name, playerId, and filtering for Raw only in Equipment\n', PL_data_2)
print()

# create box plots for quantitative variables
PL_data_2_before = PL_data_2.copy()

# box plots before and after cleaning to identify outliers

PL_data_2_before = PL_data_2.copy()

# remove bodyweight below 25 and age above 52
PL_data_2 = PL_data_2[(PL_data_2['BodyweightKg'] >= 25) & (PL_data_2['Age'] <= 52)]

# variables to compare as the only columns with outliers that were cleaned
columns_to_compare = ['BodyweightKg', 'Age']

for col in columns_to_compare:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # before cleaning
    ax1.boxplot(PL_data_2_before[col].dropna())
    ax1.set_title(f'{col} - Before Cleaning')
    ax1.set_ylabel('Weight in Kg' if col == 'BodyweightKg' else 'Years')
    
    # after cleaning
    ax2.boxplot(PL_data_2[col].dropna())
    ax2.set_title(f'{col} - After Cleaning')
    ax2.set_ylabel('Weight in Kg' if col == 'BodyweightKg' else 'Years')
    
    plt.tight_layout()
    plt.show()

# create bar charts for categorical columns Equipment and Sex

# bar chart for Sex
plt.figure(figsize=(8, 5))
PL_data_2['Sex'].value_counts().plot(kind='bar')
plt.title('Distribution of Sex')
plt.xlabel('Sex')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# bar chart for Equipment
PL_data_2['Equipment'] = PL_data_2['Equipment'].cat.remove_unused_categories()
plt.figure(figsize=(8, 5))
PL_data_2['Equipment'].value_counts().plot(kind='bar')
plt.title('Distribution of Equipment')
plt.xlabel('Equipment')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ----------------------------------
# Min Max for dataset 2
# ----------------------------------

PL_data_2_original = PL_data_2.copy()

PL_data_2.drop(columns='Equipment', inplace=True)

# show before normalization
print("Before MinMax normalization:\n")
print(PL_data_2.head(10))

# apply min-max normalization
scaler = MinMaxScaler()
PL_data_2[['BodyweightKg', 'BestSquatKg', 'BestDeadliftKg', 'Age']] = scaler.fit_transform(
    PL_data_2[['BodyweightKg', 'BestSquatKg', 'BestDeadliftKg', 'Age']]
)

# show after normalization
print("\n\nAfter MinMax normalization:\n")
print(PL_data_2.head(10))


# -----------------------------------
# create dataframe of only quantitative data
# -----------------------------------

# dataset 1
PL_data.to_csv(os.path.join(DATA_DIR, 'PowerliftData1_clean.csv'))
print(PL_data.shape)
PL_data_quantitative = PL_data[['BodyweightKg', 'Best3SquatKg', 'Best3DeadliftKg', 'Best3BenchKg', 'Age']].copy()
print()
print("Quantitative data only for dataset 1 K-means:\n")
print(PL_data_quantitative.head(10))





# dataset 2
PL_data_2_original.to_csv(os.path.join(DATA_DIR, 'PowerliftData2_clean.csv'))
PL_data_2_quantitative = PL_data_2_original[['BodyweightKg', 'BestSquatKg', 'BestDeadliftKg', 'Age']].copy()
print()
print("Quantitative data only for dataset 2 K-means:\n")
print(PL_data_2_quantitative.head(10))


# ------------------------------------------
# Formatting the data for KMeans
# ------------------------------------------

print('Dataset 2 with labels \n', PL_data_2_original.head(10), '\n')

# save Sex column to list and drop Sex and Equipment from dataset
gender = PL_data_2_original['Sex'].to_list()
print('"Sex" variable saved as list. First 20 entries. \n', gender[:20])
PL_data_2_quant = PL_data_2_original[['BodyweightKg', 'BestSquatKg', 'BestDeadliftKg', 'Age']].copy()
print('Dataset 2 after Sex and Equipment columns removed\n', PL_data_2_quant.head(10), '\n')

KMeans_data = PL_data_2_quant[['BodyweightKg', 'BestDeadliftKg', 'Age']]
print('Cleaned dataset 2 with 3 variables, prepped for KMeans. \n', KMeans_data.head(10), '\n')

# sampling the data due to large data set size
KMeans_data_sampled = KMeans_data.sample(n=1300, random_state=42)


# -------------------------------------------
# Visualizing the data before Kmeans
# -------------------------------------------


# create 3D scatter plot of the data before clustering
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

# plot all points in a single color since no clusters yet
ax.scatter(KMeans_data_sampled['BodyweightKg'], 
           KMeans_data_sampled['BestDeadliftKg'], 
           KMeans_data_sampled['Age'],
           c='gray', alpha=0.6, s=50, label='Unclustered Data')

# set axis labels
ax.set_xlabel('BodyweightKg')
ax.set_ylabel('BestDeadliftKg')
ax.set_zlabel('Age')
ax.set_title('Powerlifting Data - 3D Visualization (Before K-Means)')
ax.legend()

plt.tight_layout()
plt.show()

# hypotethical athlete for predictions
new_athlete = [[81.8, 206.81, 46]]

# --------------------------------------------
# Applying KMeans and 3D visualization with k = 2
# --------------------------------------------


# initialize Kmeans object
KMeans_data_object = KMeans(n_clusters=2, max_iter=100, random_state=42)
kmeans_fitted = KMeans_data_object.fit(KMeans_data_sampled)

# get labels
labels_KMeans_data = kmeans_fitted.labels_
print('Kmeans clusters \n', labels_KMeans_data, '\n')

# Print cluster centers
print('Cluster Centroids for k = 2 \n', KMeans_data_object.cluster_centers_, '\n')


# Get centroids
centroids = KMeans_data_object.cluster_centers_

# Graph format
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

# Cluster colors
colors = ['blue', 'red']

# Iterate over labels of dataframe
for i in range(2):
    cluster_points = KMeans_data_sampled[labels_KMeans_data == i]
    
    # Plot each point (BodyweightKg, BestDeadliftKg, Age)
    ax.scatter(cluster_points.iloc[:, 0], 
               cluster_points.iloc[:, 1], 
               cluster_points.iloc[:, 2],
               c=colors[i], label=f'Cluster {i}', alpha=0.6, s=50)
    
    # Plot each centroid
    ax.scatter(centroids[i, 0], centroids[i, 1], centroids[i, 2], 
               c=colors[i], marker='X', s=300, edgecolors='black', linewidths=2)

ax.set_xlabel('BodyweightKg')
ax.set_ylabel('BestDeadliftKg')
ax.set_zlabel('Age')
ax.set_title('K-Means Clustering - 3D Visualization (Powerlifting Data) k=2')
ax.legend()
plt.tight_layout()
plt.show()

# ----------------------------------------------------
# Compare k=2 labels to 'Sex' label, count, and plot graph
# ----------------------------------------------------

# create a temporary dataframe to properly align gender with sampled data
temp_df = PL_data_2_original[['BodyweightKg', 'BestDeadliftKg', 'Age', 'Sex']].copy()
temp_df_sampled = temp_df.loc[KMeans_data_sampled.index]

# Extract the gender labels that match the sampled data
gender_sampled = temp_df_sampled['Sex'].to_list()


# set dictionary for male/female counts
cluster_0_gender = {'M': 0, 'F': 0}
cluster_1_gender = {'M': 0, 'F': 0}

# iterate over KMeans label for k=2 and count
for idx, cluster_label in enumerate(labels_KMeans_data):
    sex = gender_sampled[idx]
    
    if cluster_label == 0:
        if sex == 'M':
            cluster_0_gender['M'] += 1
        else:
            cluster_0_gender['F'] += 1
    else:  # cluster_label == 1
        if sex == 'M':
            cluster_1_gender['M'] += 1
        else:
            cluster_1_gender['F'] += 1
            
# create bar chart of female vs male vs clusters
fig, ax = plt.subplots(figsize=(10, 6))

clusters = ['Cluster 0', 'Cluster 1']  # Define it here too
male_counts = [cluster_0_gender['M'], cluster_1_gender['M']]
female_counts = [cluster_0_gender['F'], cluster_1_gender['F']]

print("males classified as male", male_counts[0])
print("males classified as female", male_counts[1])
print("females classified as male", female_counts[0])
print("females classified as females", female_counts[1])

x = range(len(clusters))
width = 0.35

bar1 = ax.bar([i - width/2 for i in x], male_counts, width, label='Male', color='blue', alpha=0.8)
bar2 = ax.bar([i + width/2 for i in x], female_counts, width, label='Female', color='red', alpha=0.8)

ax.set_xlabel('Cluster', fontsize=12)
ax.set_ylabel('Count', fontsize=12)
ax.set_title('Gender Distribution in K-Means Clusters (k=2)', fontsize=14)
ax.set_xticks(x)
ax.set_xticklabels(clusters)
ax.legend()
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.show()

# pie chart showing gender distribution
labels = ['Men', 'Women']
male_count = male_counts[0] + male_counts[1]
female_count = female_counts[0] + female_counts[1]
total_athletes = male_count + female_count
sizes = [male_count, female_count]
colors = ['blue', 'pink']
explode = (0.05, 0)  # Slightly separate the men slice

# create pie chart
plt.figure(figsize=(10, 8))
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
        startangle=90, textprops={'fontsize': 14}, explode=explode)
plt.title('Gender Distribution in Dataset', fontsize=16, pad=20)
plt.axis('equal')

# add actual counts below chart
plt.text(0, -1.3, f'Men: {male_count} | Women: {female_count} | Total: {total_athletes}', 
         ha='center', fontsize=12)

plt.tight_layout()
plt.show()

print(f"Gender Distribution:")
print(f"  Men: {male_count} ({male_count/total_athletes*100:.1f}%)")
print(f"  Women: {female_count} ({female_count/total_athletes*100:.1f}%)")
print(f"  Total: {total_athletes}")
print()


# --------------------------------
# Hypothetical athlete for predictions
# --------------------------------

# make prediction
predicted_cluster = KMeans_data_object.predict(new_athlete)
print('New lifter predicted cluster for k=2:', predicted_cluster[0], '\n')

# --------------------------------------------
# Applying KMeans and 3D visualization with k = 3
# --------------------------------------------


# initialize Kmeans object
KMeans_data_object = KMeans(n_clusters=3, max_iter=100, random_state=42)
kmeans_fitted = KMeans_data_object.fit(KMeans_data_sampled)

# get labels
labels_KMeans_data = kmeans_fitted.labels_
print('Kmeans clusters \n', labels_KMeans_data, '\n')

# Print cluster centers
print('Cluster Centroids for k=3 \n', KMeans_data_object.cluster_centers_, '\n')

# Get centroids
centroids = KMeans_data_object.cluster_centers_

# Graph format
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

# Cluster colors
colors = ['blue', 'red', 'green']

# Iterate over labels of dataframe
for i in range(3):
    cluster_points = KMeans_data_sampled[labels_KMeans_data == i]
    
    # Plot each point (BodyweightKg, BestDeadliftKg, Age)
    ax.scatter(cluster_points.iloc[:, 0], 
               cluster_points.iloc[:, 1], 
               cluster_points.iloc[:, 2],
               c=colors[i], label=f'Cluster {i}', alpha=0.6, s=50)
    
    # Plot each centroid
    ax.scatter(centroids[i, 0], centroids[i, 1], centroids[i, 2], 
               c=colors[i], marker='X', s=300, edgecolors='black', linewidths=2)

ax.set_xlabel('BodyweightKg')
ax.set_ylabel('BestDeadliftKg')
ax.set_zlabel('Age')
ax.set_title('K-Means Clustering - 3D Visualization (Powerlifting Data) k=3')
ax.legend()
plt.tight_layout()
plt.show()

# make prediction
predicted_cluster = KMeans_data_object.predict(new_athlete)
print('New lifter predicted cluster for k=3:', predicted_cluster[0], '\n')

# --------------------------------------------
# Applying KMeans and 3D visualization with k = 4
# --------------------------------------------


# initialize Kmeans object
KMeans_data_object = KMeans(n_clusters=4, max_iter=100, random_state=42)
kmeans_fitted = KMeans_data_object.fit(KMeans_data_sampled)

# get labels
labels_KMeans_data = kmeans_fitted.labels_
print('Kmeans clusters \n', labels_KMeans_data, '\n')

# Print cluster centers
print('Cluster Centroids for k=4 \n', KMeans_data_object.cluster_centers_, '\n')

# Get centroids
centroids = KMeans_data_object.cluster_centers_

# Graph format
fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

# Cluster colors
colors = ['blue', 'red', 'green', 'purple']

# Iterate over labels of dataframe
for i in range(4):
    cluster_points = KMeans_data_sampled[labels_KMeans_data == i]
    
    # Plot each point (BodyweightKg, BestDeadliftKg, Age)
    ax.scatter(cluster_points.iloc[:, 0], 
               cluster_points.iloc[:, 1], 
               cluster_points.iloc[:, 2],
               c=colors[i], label=f'Cluster {i}', alpha=0.6, s=50)
    
    # Plot each centroid
    ax.scatter(centroids[i, 0], centroids[i, 1], centroids[i, 2], 
               c=colors[i], marker='X', s=300, edgecolors='black', linewidths=2)

ax.set_xlabel('BodyweightKg')
ax.set_ylabel('BestDeadliftKg')
ax.set_zlabel('Age')
ax.set_title('K-Means Clustering - 3D Visualization (Powerlifting Data) k=4')
ax.legend()
plt.tight_layout()
plt.show()

# make prediction
predicted_cluster = KMeans_data_object.predict(new_athlete)
print('New lifter predicted cluster for k=4:', predicted_cluster[0], '\n')

# ----------------------------
# Decision Tree Modeling - preparing dataset
#
# ----------------------------

# ----------------------------
# Add athlete_level column based on k=4 labels
# ----------------------------

print("Sampled athlete data before adding label \n", KMeans_data_sampled, '\n')

# sort clusters based on deadlift performance (column index 1 in centroids)
centroid_deadlifts = centroids[:, 1]  
sorted_cluster_indices = np.argsort(centroid_deadlifts)  # Sort from lowest to highest

# create mapping based on sorted performance
# the cluster with lowest deadlift = beginner, highest = advanced
athlete_levels = ['beginner', 'novice', 'intermediate', 'advanced']
level_mapping = {}
for rank, cluster_label in enumerate(sorted_cluster_indices):
    level_mapping[cluster_label] = athlete_levels[rank]

print('Cluster to Athlete Level Mapping (based on deadlift performance):')
for cluster, level in sorted(level_mapping.items()):
    print(f'  Cluster {cluster}: {level} (Deadlift: {centroids[cluster, 1]:.2f} kg)')
print()

# add the athlete_level column to the sampled dataframe
KMeans_data_sampled['athlete_level'] = pd.Series(labels_KMeans_data, index=KMeans_data_sampled.index).map(level_mapping)

# display the dataframe without converted datatype:
print('Powerlifting datatypes before conversion: \n', KMeans_data_sampled.dtypes, '\n')
print()

# convert dtype of athlete_level
KMeans_data_sampled['athlete_level'] = KMeans_data_sampled['athlete_level'].astype('category')

# display the dataframe with converted datatype:
print('Powerlifting datatypes after conversion: \n', KMeans_data_sampled.dtypes, '\n')
print()

# display the dataframe with the new column
print('Sampled data with athlete_level column:')
print(KMeans_data_sampled.head(20))
print()

# show distribution of athlete levels
print('Distribution of athlete levels:')
print(KMeans_data_sampled['athlete_level'].value_counts())
print()

# -------------------------------------------
# visualization of athlete level distribution
# -------------------------------------------

# use the same colors as the 3D scatter plot
cluster_colors = ['blue', 'red', 'green', 'purple']

# map colors to athlete levels based on which cluster they came from
level_colors = {}
for cluster_label, athlete_level in level_mapping.items():
    level_colors[athlete_level] = cluster_colors[cluster_label]

# create the bar chart with matching colors
plt.figure(figsize=(10, 6))
level_counts = KMeans_data_sampled['athlete_level'].value_counts()
ordered_levels = ['beginner', 'novice', 'intermediate', 'advanced']
ordered_counts = [level_counts.get(level, 0) for level in ordered_levels]
ordered_colors = [level_colors[level] for level in ordered_levels]

plt.bar(ordered_levels, ordered_counts, color=ordered_colors, alpha=0.8)
plt.title('Distribution of Athlete Levels (k=4 K-Means Clustering)')
plt.xlabel('Athlete Level')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# --------------------------------------
# split dataset into training and test, remove and save labels
# --------------------------------------

PL_Train, PL_Test=train_test_split(KMeans_data_sampled, random_state=11,
                                   test_size=0.2, stratify=KMeans_data_sampled['athlete_level'])
print("The Powerlifting Training Data is\n", PL_Train.head(10), '\n')
print(PL_Train.shape)
print()


# save the label
TrainLabel = PL_Train["athlete_level"]
print('Powerlifting Data Training Label \n', TrainLabel.head(10))
print()



print("The Powerlifting Testing Data is\n", PL_Test.head(10), '\n')
print(PL_Test.shape)
print()

# save the label
TestLabel = PL_Test["athlete_level"]
print('Powerlifting Data Testing Label \n', TestLabel.head(10))
print()



# -------------------------------------------
# Visualizations for Training and Test Labels
# -------------------------------------------

# bar chart for training dataset labels
plt.figure(figsize=(10, 6))
train_counts = TrainLabel.value_counts()
ordered_train_counts = [train_counts.get(level, 0) for level in ordered_levels]
ordered_train_colors = [level_colors[level] for level in ordered_levels]

plt.bar(ordered_levels, ordered_train_counts, color=ordered_train_colors, alpha=0.8)
plt.title('Distribution of Athlete Levels in Training Dataset')
plt.xlabel('Athlete Level')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

# pie chart for test dataset labels
plt.figure(figsize=(10, 8))
test_counts = TestLabel.value_counts()
test_levels = test_counts.index.tolist()
test_values = test_counts.values.tolist()
test_pie_colors = [level_colors[level] for level in test_levels]

plt.pie(test_values, labels=test_levels, colors=test_pie_colors, autopct='%1.1f%%', 
        startangle=90, textprops={'fontsize': 12})
plt.title('Distribution of Athlete Levels in Test Dataset', fontsize=14, pad=20)
plt.axis('equal')
plt.tight_layout()
plt.show()

print('Training dataset label distribution:')
print(TrainLabel.value_counts())
print('\nTest dataset label distribution:')
print(TestLabel.value_counts())
print()

# -------------------------------------------
# Scatter plot: Age vs Strength (Training Dataset)
# -------------------------------------------

plt.figure(figsize=(12, 8))

# plot each athlete level separately to control colors
for level in ordered_levels:
    # filter training data for this athlete level
    level_data = PL_Train[PL_Train['athlete_level'] == level]
    
    plt.scatter(level_data['Age'], 
                level_data['BestDeadliftKg'],
                c=level_colors[level],
                label=level.capitalize(),
                alpha=0.6,
                s=50,
                edgecolors='black',
                linewidth=0.5)

plt.xlabel('Age (years)', fontsize=12)
plt.ylabel('Best Deadlift (kg)', fontsize=12)
plt.title('Age vs Strength in Training Dataset (Color-coded by Athlete Level)', fontsize=14)
plt.legend(title='Athlete Level', fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# -------------------------------------------
# Scatter plot: Age vs Strength (Testing Dataset)
# -------------------------------------------

plt.figure(figsize=(12, 8))

# Plot each athlete level separately to control colors
for level in ordered_levels:
    # Filter training data for this athlete level
    level_data = PL_Test[PL_Test['athlete_level'] == level]
    
    plt.scatter(level_data['Age'], 
                level_data['BestDeadliftKg'],
                c=level_colors[level],
                label=level.capitalize(),
                alpha=0.6,
                s=50,
                edgecolors='black',
                linewidth=0.5)

plt.xlabel('Age (years)', fontsize=12)
plt.ylabel('Best Deadlift (kg)', fontsize=12)
plt.title('Age vs Strength in Testing Dataset (Color-coded by Athlete Level)', fontsize=14)
plt.legend(title='Athlete Level', fontsize=10)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()


# ------------------------------------
# Training and Testing the model
# ------------------------------------

# remove the label from the Training dataset
PL_Train = PL_Train.drop(["athlete_level"], axis=1)
print('Powerlifting Data Training DF with label removed \n', PL_Train.head(10))
print('\n\n\n')

# remove the label from Test dataset
PL_Test = PL_Test.drop(["athlete_level"], axis=1)
print('Powerlifting Data Testing DF with label removed \n', PL_Test.head(10))
print()

# initialize the Decision Tree Classifier
PL_model = DecisionTreeClassifier(random_state=42, max_depth=10)

# train the model using training data and saved labels
PL_model.fit(PL_Train, TrainLabel)


print()

# make predictions on the training set (to check training accuracy)
train_predictions = PL_model.predict(PL_Train)
train_accuracy = accuracy_score(TrainLabel, train_predictions)

# make predictions on the test set
test_predictions = PL_model.predict(PL_Test)
test_accuracy = accuracy_score(TestLabel, test_predictions)

# display classification report
print("Classification Report (Test Set):")
print(classification_report(TestLabel, test_predictions))
print()

# display built-in confusion matrix
print("Confusion Matrix (Test Set):")
conf_matrix = confusion_matrix(TestLabel, test_predictions, labels=ordered_levels)
print(conf_matrix)
print()

# -----------------------------
# Confusion Matrix with Seaborn
# code adapted from Module 8 exploration
# https://canvas.oregonstate.edu/courses/2026331/pages/exploration-model-accuracies-and-confusion-matrices-using-python?module_item_id=25805942
# -----------------------------

# Labels for the confusion matrix
labels = ['beginner', 'novice', 'intermediate', 'advanced']

# Create the basic confusion matrix
My_Conf_Mat = confusion_matrix(TestLabel, test_predictions, labels=labels)
print("Confusion Matrix (Test Set):")
print(My_Conf_Mat)
print()

# Create the fancy confusion matrix using Seaborn
plt.figure(figsize=(10, 8))
sns.heatmap(My_Conf_Mat, annot=True, fmt='d', cmap='Blues', 
            xticklabels=labels, yticklabels=labels, cbar=False)
plt.title("Confusion Matrix for Athlete Level Predictions", fontsize=20)
plt.xlabel("Predicted", fontsize=15)
plt.ylabel("Actual", fontsize=15)
plt.tight_layout()
plt.show()

# --------------------------------
# Decision Tree Visualization
# --------------------------------

plt.figure(figsize=(35, 25))

# initialize the tree
PL_Decision_Tree=tree.plot_tree(PL_model,
                
                   feature_names=PL_Train.columns, 
                   class_names=PL_model.classes_,
                   filled=True, fontsize=10)

# set tree visualization parameters and save
plt.title("Powerlifting Decision Tree for Athlete Level", fontsize=22, pad=20)
plt.tight_layout()
plt.savefig("MyTree.png", dpi=300, bbox_inches='tight')
plt.show()


# ---------------------
# Predict New Athlete
# ---------------------

print("New athlete with age 46, deadlift of 206kg, and bodyweight of 80kg.\n")
print('[80, 206, 46] \n')
new_athlete = [[80, 206, 46]]

prediction = PL_model.predict(new_athlete)
print(f"Predicted Athlete level: {prediction[0]}")

# -------------------------------------------
# Gender Distribution by Athlete Level
# -------------------------------------------

# get gender data aligned with sampled data
temp_df_gender = PL_data_2_original[['BodyweightKg', 'BestDeadliftKg', 'Age', 'Sex']].copy()
temp_df_gender_sampled = temp_df_gender.loc[KMeans_data_sampled.index]

# add gender to the sampled dataframe temporarily for analysis
KMeans_data_sampled_with_gender = KMeans_data_sampled.copy()
KMeans_data_sampled_with_gender['Sex'] = temp_df_gender_sampled['Sex']

# count males and females in each athlete level
print("Gender Distribution by Athlete Level:")
print()

gender_by_level = {}
ordered_levels = ['beginner', 'novice', 'intermediate', 'advanced']

for level in ordered_levels:
    level_data = KMeans_data_sampled_with_gender[KMeans_data_sampled_with_gender['athlete_level'] == level]
    male_count = (level_data['Sex'] == 'M').sum()
    female_count = (level_data['Sex'] == 'F').sum()
    total = male_count + female_count
    
    gender_by_level[level] = {'M': male_count, 'F': female_count, 'Total': total}
    
    print(f"{level.capitalize()}:")
    print(f"  Males: {male_count} ({male_count/total*100:.1f}%)")
    print(f"  Females: {female_count} ({female_count/total*100:.1f}%)")
    print(f"  Total: {total}")
    print()

# overall totals
total_males = sum([gender_by_level[level]['M'] for level in ordered_levels])
total_females = sum([gender_by_level[level]['F'] for level in ordered_levels])
grand_total = total_males + total_females

print(f"Overall Totals:")
print(f"  Males: {total_males} ({total_males/grand_total*100:.1f}%)")
print(f"  Females: {total_females} ({total_females/grand_total*100:.1f}%)")
print(f"  Total: {grand_total}")
print()

# Bar chart for gender distribution of athlete levels

# create grouped bar chart
fig, ax = plt.subplots(figsize=(12, 7))

x = np.arange(len(ordered_levels))
width = 0.35

male_counts = [gender_by_level[level]['M'] for level in ordered_levels]
female_counts = [gender_by_level[level]['F'] for level in ordered_levels]

bar1 = ax.bar(x - width/2, male_counts, width, label='Male', color='blue', alpha=0.8)
bar2 = ax.bar(x + width/2, female_counts, width, label='Female', color='pink', alpha=0.8)

ax.set_xlabel('Athlete Level', fontsize=13)
ax.set_ylabel('Count', fontsize=13)
ax.set_title('Gender Distribution by Athlete Level', fontsize=15)
ax.set_xticks(x)
ax.set_xticklabels([level.capitalize() for level in ordered_levels])
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3, axis='y')

# add labels on bars
for bar in bar1:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontsize=10)

for bar in bar2:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.show()