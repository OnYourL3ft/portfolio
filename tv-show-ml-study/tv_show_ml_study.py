# Brandon Smith
# CS 432
# Winter 2026
# Individual Project Final

import os
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from pandas.plotting import parallel_coordinates
import matplotlib.cm as cm
from sklearn.cluster import AgglomerativeClustering, KMeans
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
import seaborn as sns
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, silhouette_score
from sklearn.tree import DecisionTreeClassifier
from sklearn import tree
from matplotlib.colors import LogNorm
from sklearn.naive_bayes import GaussianNB, BernoulliNB
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.ensemble import AdaBoostClassifier
from sklearn.neighbors import KNeighborsClassifier

# data files live in the data/ folder next to this script
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')


# ---------------------------------
# Process first dataset -TMDB
# ---------------------------------


# variable to hold absolute file path for dataset 1
filepath = os.path.join(DATA_DIR, 'TMDB.csv')


# initalize dataframe and read CSV into dataframe
tmdb_df = pd.read_csv(filepath)


# set console display options for dataframe
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 400)
pd.set_option('display.max_columns', 12)
pd.set_option('display.max_rows', 12)
#pd.set_option('display.min_rows', 8)

# print number of rows and columns for each dataframe
print(tmdb_df.shape)
print('Uncleaned Dataset 1\n', tmdb_df)
print()
print('Data types in uncleaned dataset\n', tmdb_df.dtypes, '\n')

# drop rid of columns that do not serve purpose of data analysis for this project
drop_cols = ['id', 'overview', 'adult', 'backdrop_path', 'homepage', 'in_production', 'original_name', 'popularity', 'poster_path', 'status', 'tagline', 'created_by',
'production_companies', 'production_countries', 'languages', 'spoken_languages']

tmdb_df.drop(columns=drop_cols, inplace=True)

print('Dataset 1 with dropped columns. \n', tmdb_df)
print(tmdb_df.shape)
print('Data types of remaining columns for Dataset 1. \n', tmdb_df.dtypes)

# -------------------
# tmdb_df data visualizations
# -------------------

# count NaN values for each column
nan_counts = tmdb_df.isna().sum()

# create the bar chart
plt.figure(figsize=(12, 6))
plt.bar(nan_counts.index, nan_counts.values, color='steelblue', edgecolor='black')
plt.xlabel('Columns', fontsize=12)
plt.ylabel('Number of NaN Values', fontsize=12)
plt.title('Missing Data (NaN) Count by Column in TMDB Dataset', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.show()


# remove rows containing any NaN values
print(f'Shape before cleaning: {tmdb_df.shape}')
tmdb_df.dropna(inplace=True)
print(f'Shape after cleaning: {tmdb_df.shape}')
print()
print('Cleaned Dataset:\n', tmdb_df)

# verify no NaN values remain
print('NaN counts after cleaning:')
print(tmdb_df.isna().sum())

# Define the rating buckets
def categorize_rating(rating):
    if 0 <= rating <= 2.5:
        return '0-2.5'
    elif 2.6 <= rating <= 5.0:
        return '2.6-5.0'
    elif 5.1 <= rating <= 7.5:
        return '5.1-7.5'
    elif 7.6 <= rating <= 10.0:
        return '7.6-10.0'
    else:
        return 'Other'

# apply the buckets of ratings
rating_buckets = tmdb_df['vote_average'].apply(categorize_rating)

# count entries in each bucket
bucket_counts = rating_buckets.value_counts()

# define the order of buckets for consistent display
bucket_order = ['0-2.5', '2.6-5.0', '5.1-7.5', '7.6-10.0']
bucket_counts = bucket_counts.reindex(bucket_order, fill_value=0)


# create pie chart of ratings buckets
plt.figure(figsize=(10, 8))
colors = ['purple', 'blue', 'red', 'yellow']
explode = (0.05, 0.05, 0.05, 0.05)  

plt.pie(bucket_counts.values, 
        labels=bucket_counts.index, 
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        explode=explode,
        shadow=True,
        textprops={'fontsize': 12, 'fontweight': 'bold'})

plt.title('Distribution of Vote Averages by Rating Bucket', 
          fontsize=14, fontweight='bold', pad=20)
plt.axis('equal')  # Equal aspect ratio ensures pie chart is circular
plt.tight_layout()
plt.show()

# remove entries with ratings below 5.0
print(f'Shape before filtering: {tmdb_df.shape}')
tmdb_df = tmdb_df[tmdb_df['vote_average'] > 5.0]
print(f'Shape after filtering: {tmdb_df.shape}')
print(f'Rows removed: {tmdb_df.shape[0]}')
print()
print('Filtered Dataset:\n', tmdb_df)

# display new pie chart showing ratings below 5.0 removed. 
rating_buckets = tmdb_df['vote_average'].apply(categorize_rating)

# count entries in each bucket
bucket_counts = rating_buckets.value_counts()

# define the order of buckets for consistent display
bucket_order = ['0-2.5', '2.6-5.0', '5.1-7.5', '7.6-10.0']
bucket_counts = bucket_counts.reindex(bucket_order, fill_value=0)

# print the counts
print('Rating Distribution (After Filtering):')
for bucket, count in bucket_counts.items():
    percentage = (count / bucket_counts.sum()) * 100
    print(f'{bucket}: {count} entries ({percentage:.2f}%)')
print(f'\nTotal entries: {bucket_counts.sum()}')

# create the pie chart
plt.figure(figsize=(10, 8))
colors = ['purple', 'blue', 'red', 'yellow']
explode = (0.05, 0.05, 0.05, 0.05)  # Slightly separate all slices

plt.pie(bucket_counts.values, 
        labels=bucket_counts.index, 
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        explode=explode,
        shadow=True,
        textprops={'fontsize': 12, 'fontweight': 'bold'})

plt.title('Distribution of Vote Averages by Rating Bucket (Filtered)', 
          fontsize=14, fontweight='bold', pad=20)
plt.axis('equal')  # Equal aspect ratio ensures pie chart is circular
plt.tight_layout()
plt.show()

print('Data types of remaining columns for Dataset 1. \n', tmdb_df.dtypes)

# convert datatypes of dataframe to correct types

tmdb_df['first_air_date'] = pd.to_datetime(tmdb_df['first_air_date'], errors='coerce')
tmdb_df['last_air_date'] = pd.to_datetime(tmdb_df['last_air_date'], errors='coerce')

# convert to categorical
tmdb_df['original_language'] = tmdb_df['original_language'].astype('category')
tmdb_df['type'] = tmdb_df['type'].astype('category')
tmdb_df['origin_country'] = tmdb_df['origin_country'].astype('category')

# verify the datatype conversions
print('Data types after conversion:')
print(tmdb_df.dtypes)
print()


print(tmdb_df.shape)
print('Cleaned TMDB Dataset \n', tmdb_df)
print()


# ---------------------------------
# Process second dataset - Primary
# ---------------------------------


# variable to hold absolute file path for dataset 1
filepath = os.path.join(DATA_DIR, 'Primary.csv')


# initalize dataframe and read CSV into dataframe
Primary_df = pd.read_csv(filepath)

# print number of rows and columns for each dataframe
print(Primary_df.shape)
print('Uncleaned Dataset 2\n', Primary_df)
print()
print('Data types in uncleaned dataset\n', Primary_df.dtypes, '\n')

# drop rid of columns that do not serve purpose of data analysis for this project
drop_cols = ['Summary', 'Schedule (days)', 'Schedule (time)', 'Character Names', 'Person Names', 'Official Site']

Primary_df.drop(columns=drop_cols, inplace=True)

print('Dataset 2 with dropped columns. \n', Primary_df)
print(Primary_df.shape)
print('Data types of remaining columns for Dataset 2. \n', Primary_df.dtypes)

# count NaN values

nan_counts = Primary_df.isna().sum()

# create the bar chart
plt.figure(figsize=(12, 6))
plt.bar(nan_counts.index, nan_counts.values, color='steelblue', edgecolor='black')
plt.xlabel('Columns', fontsize=12)
plt.ylabel('Number of NaN Values', fontsize=12)
plt.title('Missing Data (NaN) Count by Column in Dataset 2', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.show()

# remove rows containing any NaN values
print(f'Shape before cleaning: {Primary_df.shape}')
Primary_df.dropna(inplace=True)
print(f'Shape after cleaning: {Primary_df.shape}')
print()
print('Cleaned Dataset:\n', Primary_df)

# verify no NaN values remain
print('NaN counts after cleaning:')
print(Primary_df.isna().sum())

# ---------------------------------------
# visualize proportion of low ratings shows
# ---------------------------------------
rating_buckets = Primary_df['Rating'].apply(categorize_rating)

# count entries in each bucket
bucket_counts = rating_buckets.value_counts()
bucket_order = ['0-2.5', '2.6-5.0', '5.1-7.5', '7.6-10.0']
bucket_counts = bucket_counts.reindex(bucket_order, fill_value=0)

# calculate percentages
percentages = (bucket_counts / bucket_counts.sum() * 100)

# print the statistics
print('Rating Distribution for Primary_df:')
for bucket, count in bucket_counts.items():
    percentage = (count / bucket_counts.sum()) * 100
    print(f'{bucket}: {count} entries ({percentage:.2f}%)')
print(f'\nTotal entries: {bucket_counts.sum()}')

colors = ['purple', 'blue', 'red', 'yellow']

# create stacked bar chart
plt.figure(figsize=(12, 6))

left_position = 0
for i, bucket in enumerate(bucket_order):
    plt.barh([0], [percentages[bucket]], left=[left_position], 
             color=colors[i], label=bucket, edgecolor='black', height=0.5)
    # Add percentage labels on each segment
    if percentages[bucket] > 3:  
        plt.text(left_position + percentages[bucket]/2, 0, f'{percentages[bucket]:.1f}%', 
                ha='center', va='center', fontweight='bold', fontsize=12)
    left_position += percentages[bucket]

plt.xlim(0, 100)
plt.ylim(-0.5, 0.5)
plt.yticks([])
plt.xlabel('Percentage (%)', fontsize=12)
plt.title('Rating Distribution - Primary_df ', fontsize=14, fontweight='bold')
plt.legend(loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=4, fontsize=11)
plt.grid(axis='x', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.show()

# remove rows with rating of 5.0 or below
print(f'Shape before filtering: {Primary_df.shape}')
Primary_df = Primary_df[Primary_df['Rating'] > 5.0]
print(f'Shape after filtering: {Primary_df.shape}')
print(f'Rows removed: {Primary_df.shape[0]}')
print()
print('Filtered Primary_df:\n', Primary_df)

# confirm the minimum rating is now above 5.0
print(f'\nMinimum rating after filtering: {Primary_df["Rating"].min()}')
print(f'Maximum rating after filtering: {Primary_df["Rating"].max()}')

# visualize the show type categories

# count the occurrences of each show type
type_counts = Primary_df['Type'].value_counts()

# create bar chart
plt.figure(figsize=(10, 6))
plt.bar(type_counts.index, type_counts.values, color='steelblue', edgecolor='black')
plt.xlabel('Type', fontsize=12)
plt.ylabel('Number of Entries', fontsize=12)
plt.title('Distribution of Types in Primary_df', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')

# add value labels on top of bars
for i, (type_name, count) in enumerate(zip(type_counts.index, type_counts.values)):
    plt.text(i, count + (max(type_counts.values) * 0.01), str(count), 
             ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()

# show data types and convert if necessary
print('Data types in cleaned dataset\n', Primary_df.dtypes, '\n')

# convert data types
Primary_df['End Date'] = pd.to_datetime(Primary_df['End Date'], errors='coerce')
Primary_df['Premier Date'] = pd.to_datetime(Primary_df['Premiere Date'], errors='coerce')
Primary_df['Type'] = Primary_df['Type'].astype('category')

# display converted data types
print()
print('Data types converted in cleaned dataset\n', Primary_df.dtypes, '\n')

print('Cleaned Dataset 2 \n', Primary_df)
print(Primary_df.shape)

# -----------------------------------------
# IMDB dataset processing/cleaning
# ----------------------------------------

# variable to hold absolute file path for dataset 1
filepath = os.path.join(DATA_DIR, 'IMDB.csv')


# initalize dataframe and read CSV into dataframe
IMDB = pd.read_csv(filepath)

# print number of rows and columns for each dataframe
print(IMDB.shape)
print('Uncleaned IMDB dataset \n', IMDB)
print()
print('IMDB dataset datatypes', IMDB.dtypes)

# drop all columns except Series_Title and IMDB_rating
drop_cols = ['Runtime_of_Series', 'Certificate', 'Runtime_of_Episodes', 'Star1', 'Star2',
             'Star3', 'Star4', 'No_of_Votes', 'Poster_Link', 'Genre', 'Overview']

IMDB.drop(columns=drop_cols, inplace=True)

print('IMDB dataset with dropped columns. \n', IMDB)
print()
print(IMDB.shape)
print('Data types of remaining columns for IMDB dataset. \n', IMDB.dtypes)
print()
print('IMDB dataset after dropped columns \n', IMDB)

# show NaN counts in bar chart

nan_counts = IMDB.isna().sum()

# print the NaN counts
print('NaN counts per column in IMDB dataset:')
print(nan_counts)
print(f'\nTotal NaN values in dataset: {nan_counts.sum()}')

# create the bar chart
plt.figure(figsize=(12, 6))
plt.bar(nan_counts.index, nan_counts.values, color='steelblue', edgecolor='black')
plt.xlabel('Columns', fontsize=12)
plt.ylabel('Number of NaN Values', fontsize=12)
plt.title('Missing Data (NaN) Count by Column in IMDB Dataset', fontsize=14, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.show()

# determine if ratings outliers by histogram
plt.figure(figsize=(12, 6))
plt.hist(IMDB['IMDB_Rating'], bins=90, range=(1, 10), color='blue', edgecolor='black')
plt.xlabel('IMDB Rating', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Distribution of IMDB Ratings', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()

# show proportion of ratings that fall between 6 and 10 in pie chart
def categorize_imdb_rating(rating):
    if rating < 6.0:
        return 'Below 6.0'
    else:
        return '6.0 - 10.0'

# apply categorization
rating_categories = IMDB['IMDB_Rating'].apply(categorize_imdb_rating)

# count entries in each category
category_counts = rating_categories.value_counts()

# create pie chart
plt.figure(figsize=(10, 8))
colors = ['red', 'green']  # Red for below 6, green for 6-10
explode = (0.05, 0.05)

plt.pie(category_counts.values, 
        labels=category_counts.index, 
        autopct='%1.1f%%',
        startangle=90,
        colors=colors,
        explode=explode,
        shadow=True,
        textprops={'fontsize': 12, 'fontweight': 'bold'})

plt.title('Distribution of IMDB Ratings: Below 6.0 vs 6.0-10.0', 
          fontsize=14, fontweight='bold', pad=20)
plt.axis('equal')
plt.tight_layout()
plt.show()

# --------------------------------------
# Metacritic dataset
# --------------------------------------

# variable to hold absolute file path for Metacritic dataset
filepath = os.path.join(DATA_DIR, 'Metacritic.csv')


# initalize dataframe and read CSV into dataframe
Metacritic = pd.read_csv(filepath)

# print number of rows and columns for each dataframe
print(Metacritic.shape)
print('Uncleaned Metacritic dataset \n', Metacritic)
print()
print('Metacritic dataset datatypes', Metacritic.dtypes)

# drop all columns except Series_Title and IMDB_rating
drop_cols = ['id', 'release_date', 'sort_no', 'summary']

Metacritic.drop(columns=drop_cols, inplace=True)

print('Metacritic dataset with dropped columns. \n', Metacritic)
print()
print(Metacritic.shape)
print('Data types of remaining columns for Metacritic dataset. \n', Metacritic.dtypes)
print()
print('Metacritic dataset after dropped columns \n', Metacritic)

# ------------
# explore errant entries in Metacritic data
# -----------------------------------

# separate numeric and non-numeric entries
numeric_entries = pd.to_numeric(Metacritic['user_score'], errors='coerce').notna().sum()
non_numeric_entries = pd.to_numeric(Metacritic['user_score'], errors='coerce').isna().sum()

# create data for bar chart
categories = ['Numeric Entries', 'Non-Numeric Entries']
counts = [numeric_entries, non_numeric_entries]


# show examples of non-numeric values
non_numeric_mask = pd.to_numeric(Metacritic['user_score'], errors='coerce').isna()
print('Unique non-numeric values:')
print(Metacritic[non_numeric_mask]['user_score'].value_counts())
print()

# create bar chart
plt.figure(figsize=(10, 6))
colors = ['green', 'red']  # Green for valid, red for errant
bars = plt.bar(categories, counts, color=colors, edgecolor='black', width=0.6)

plt.ylabel('Number of Entries', fontsize=12)
plt.title('Numeric vs Non-Numeric Entries in User Score - Metacritic', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')

# add value labels on top of bars
for i, (category, count) in enumerate(zip(categories, counts)):
    plt.text(i, count + (max(counts) * 0.01), str(count), 
             ha='center', va='bottom', fontweight='bold', fontsize=12)

plt.tight_layout()
plt.show()

# remove entries that contain 'tbd' in the user score field
print(f'Shape before removing tbd: {Metacritic.shape}')
Metacritic = Metacritic[Metacritic['user_score'] != 'tbd']
print(f'Shape after removing tbd: {Metacritic.shape}')
print(f'Rows removed: {Metacritic.shape[0]}')
print()
print('Filtered Metacritic Dataset:\n', Metacritic)

# verify no 'tbd' values remain with new bar chart
numeric_entries = pd.to_numeric(Metacritic['user_score'], errors='coerce').notna().sum()
non_numeric_entries = pd.to_numeric(Metacritic['user_score'], errors='coerce').isna().sum()

# create data for bar chart
categories = ['Numeric Entries', 'Non-Numeric Entries']
counts = [numeric_entries, non_numeric_entries]


# create bar chart
plt.figure(figsize=(10, 6))
colors = ['green', 'red']  # Green for valid, red for errant
bars = plt.bar(categories, counts, color=colors, edgecolor='black', width=0.6)

plt.ylabel('Number of Entries', fontsize=12)
plt.title('Numeric vs Non-Numeric Entries in User Score - Metacritic (After Cleaning)', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3, linestyle='--')

# add value labels on top of bars
for i, (category, count) in enumerate(zip(categories, counts)):
    plt.text(i, count + (max(counts) * 0.01) if count > 0 else 50, str(count), 
             ha='center', va='bottom', fontweight='bold', fontsize=12)

plt.tight_layout()
plt.show()

# create histogram of user_scores
Metacritic['user_score'] = pd.to_numeric(Metacritic['user_score'], errors='coerce')

# create histogram with proper range and bins for 0.1 increments
plt.figure(figsize=(12, 6))
# use 100 bins for 0-10 range (0.1 increments)
plt.hist(Metacritic['user_score'].dropna(), bins=100, range=(0, 10), color='blue', edgecolor='black')
plt.xlabel('User Score', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Distribution of User Scores - Metacritic', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.xticks(range(0, 11, 1))  # Show ticks from 0 to 10
plt.tight_layout()
plt.show()

# histogram of metascore
plt.figure(figsize=(12, 6))
# use 100 bins for 0-100 range (increments of 1)
plt.hist(Metacritic['metascore'].dropna(), bins=100, range=(0, 100), color='blue', edgecolor='black')
plt.xlabel('Metascore', fontsize=12)
plt.ylabel('Frequency', fontsize=12)
plt.title('Distribution of Metascores - Metacritic', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.xticks(range(0, 101, 10))  # Show ticks from 0 to 100 in increments of 10
plt.tight_layout()
plt.show()

# convert user_score column to float datatype
Metacritic['user_score'] = Metacritic['user_score'].astype('float64')

# verify the conversion
print('Data types after conversion:')
print(Metacritic.dtypes)
print()

# calculate average user_score and metascore across all seasons of a show
# add those scores to the Metacritic dataframe

def extract_show_name(title):
    import re
    # Remove common season patterns
    show_name = re.split(r':\s*Season\s*\d+|:\s*Series\s*\d+|-\s*Season\s*\d+|-\s*Series\s*\d+', str(title), flags=re.IGNORECASE)[0]
    return show_name.strip()

# apply the extraction to create show_name column
Metacritic['show_name'] = Metacritic['title'].apply(extract_show_name)

# calculate average ratings for each show
show_averages = Metacritic.groupby('show_name').agg({
    'user_score': 'mean',
    'metascore': 'mean'
}).reset_index()

# rename columns
show_averages.columns = ['show_name', 'avg_user_score', 'avg_metascore']

# round the averages
show_averages['avg_user_score'] = show_averages['avg_user_score'].round(2)
show_averages['avg_metascore'] = show_averages['avg_metascore'].round(2)

# add the averages back into the original dataframe
Metacritic = Metacritic.merge(show_averages, on='show_name', how='left')

# Display the updated dataframe
print('Updated Metacritic DataFrame with average ratings:')
print(Metacritic[['title', 'user_score', 'avg_user_score', 'metascore', 'avg_metascore']])
print()

print(Metacritic.head(10))
print()


# -------------------------
# Week 3 - KMeans and PCA 
#
# -------------------------

# ------------------------
# Data prep
# Add tmdb user ratings to Primary_df and drop irrelevant columns
# ------------------------

# rename "name" column to "Name" to match Primary_df
tmdb_df.rename(columns={'name': 'Name'}, inplace=True)

# merge the TMDB ratings into Primary_df
Primary_df = Primary_df.merge(
    tmdb_df[['Name', 'vote_average', 'vote_count']], 
    on='Name', 
    how='left'
)


print("Merged TMDB and Primary dataframe to add vote_average and vote_count \n", Primary_df)
print()

# drop rows where no vote_count or vote_average
Primary_df.dropna(inplace=True)

# create dataframe copy for use in Bernoulli NB model
Bernoulli_df = Primary_df.copy()

# drop columns not needed for PCA and KMeans from Primary_df
drop_cols = ['Name', 'End Date', 'Premiere Date', 'Genres', 'Premier Date', 'Language']

Primary_df.drop(columns=drop_cols, inplace=True)

print('Primary_df merged with TMBD dataframe with dropped columns. \n', Primary_df)
print()
print(Primary_df.shape)
print()
print('Data types of remaining columns for Primary_df. \n', Primary_df.dtypes, "\n")

# convert datatype of Network column to category
Primary_df['Network'] = Primary_df['Network'].astype('category')
Primary_df['Type'] = Primary_df['Type'].astype('category')

# remove and save labels
network_labels = Primary_df['Network'].tolist()
show_type_labels = Primary_df['Type'].tolist()

Primary_df.to_csv(os.path.join(DATA_DIR, 'MergedCleanDF.csv'))



# drop the label columns from the dataframe
Primary_df.drop(['Network'], axis=1, inplace=True)
print("TV show dataframe with show Type, that will be used as label\n", Primary_df)
print()

DTC_df = Primary_df.copy()
Primary_df.drop(['Type'], axis=1, inplace=True)
print("TV show dataframe after Type saved to list and dropped\n", Primary_df)
print()

# change name of merged columns
Primary_df.rename(columns={'vote_average': 'User_Rating'}, inplace=True)

print("Merged dataframe with dropped columns and merged user ratings and vote count\n", Primary_df)
print()




# ---------------------------
# KMeans
# ---------------------------

# scale data since vote_count is large compared to other columns
scaler = StandardScaler()
Primary_scaled = scaler.fit_transform(Primary_df)
Primary_scaled_df = pd.DataFrame(Primary_scaled, columns=Primary_df.columns)

print("Scaled Primary Data\n ", Primary_scaled, "\n")
print("Scaled TV dataframe: \n", Primary_scaled_df, "\n")


# determine the optimal k clusters using silhouette score
sil = []
kmax = 10

for k in range(2, kmax + 1):
    kmeans = KMeans(n_clusters=k, max_iter=100, random_state=42).fit(Primary_scaled)
    labels = kmeans.labels_
    sil.append(silhouette_score(Primary_scaled, labels, metric='euclidean'))


# the best k (highest silhouette score)
best_k = sil.index(max(sil)) + 2
print('Best k value = ', best_k)

# plot the silhouette scores
plt.figure(figsize=(10, 6))
plt.plot(range(2, kmax + 1), sil, 'bo-', linewidth=2, markersize=8)
plt.xlabel('Number of Clusters (k)', fontsize=12)
plt.ylabel('Silhouette Score', fontsize=12)
plt.title('Silhouette Score vs Number of Clusters', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.xticks(range(2, kmax + 1))

# instantiation with k=2 due to silhouette score
kmeans_object = KMeans(n_clusters = 2, max_iter=100)
kmeans_TV = kmeans_object.fit(Primary_scaled)

# get cluster labels: 
labelsTV = kmeans_TV.labels_
print(labelsTV)

# create dataframe with scaled data and cluster labels
plot_df = pd.DataFrame(Primary_scaled, columns=Primary_df.columns)
plot_df['Cluster'] = labelsTV

# plot a parellel coordinates plot since KMeans data is 6D
plt.figure(figsize=(14, 8))
parallel_coordinates(plot_df, 'Cluster', colormap='viridis', alpha=0.5)
plt.title('KMeans Clustering - Parallel Coordinates (k=2)', fontsize=14, fontweight='bold')
plt.xlabel('Features', fontsize=12)
plt.ylabel('Scaled Values', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# determine optimal k clusters using elbow method

inertia = []
kmax = 10

for k in range(2, kmax + 1):
    kmeans = KMeans(n_clusters=k, max_iter=100, random_state=42).fit(Primary_scaled)
    inertia.append(kmeans.inertia_)

# Plot elbow curve
plt.figure(figsize=(10, 6))
plt.plot(range(2, kmax + 1), inertia, 'bo-', linewidth=2, markersize=8)
plt.xlabel('Number of Clusters (k)', fontsize=12)
plt.ylabel('Inertia', fontsize=12)
plt.title('Elbow Method for Optimal k', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.xticks(range(2, kmax + 1))
plt.tight_layout()
plt.show()

kmeans_object = KMeans(n_clusters = 6, max_iter=100)
kmeans_TV = kmeans_object.fit(Primary_scaled)

# get cluster labels: 
labelsTV = kmeans_TV.labels_
print(labelsTV)

# create dataframe with scaled data and cluster labels
plot_df = pd.DataFrame(Primary_scaled, columns=Primary_df.columns)
plot_df['Cluster'] = labelsTV

# plot a parellel coordinates plot since KMeans data is 6D
plt.figure(figsize=(14, 8))
parallel_coordinates(plot_df, 'Cluster', colormap='plasma', alpha=0.5)
plt.title('KMeans Clustering - Parallel Coordinates (k=6)', fontsize=14, fontweight='bold')
plt.xlabel('Features', fontsize=12)
plt.ylabel('Scaled Values', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# use k = 5 since elbow method could also indicate 5 is an optimal value to use
kmeans_object = KMeans(n_clusters = 5, max_iter=100)
kmeans_TV = kmeans_object.fit(Primary_scaled)

# get cluster labels: 
labelsTV = kmeans_TV.labels_
print(labelsTV)

# create dataframe with scaled data and cluster labels
plot_df = pd.DataFrame(Primary_scaled, columns=Primary_df.columns)
plot_df['Cluster'] = labelsTV

# plot a parellel coordinates plot since KMeans data is 6D
plt.figure(figsize=(14, 8))
parallel_coordinates(plot_df, 'Cluster', colormap='plasma', alpha=0.5)
plt.title('KMeans Clustering - Parallel Coordinates (k=5)', fontsize=14, fontweight='bold')
plt.xlabel('Features', fontsize=12)
plt.ylabel('Scaled Values', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# plot cluster centroids on parallel coordinates plot for k=5 and k=6 to better
# visualize trends. Plotting of each individual TV show was too noisy
for k in [2, 5, 6, 5]:
    kmeans = KMeans(n_clusters=k, max_iter=100, random_state=42)
    kmeans.fit(Primary_scaled)
    
    plt.figure(figsize=(12, 6))
    
    # set color
    colors = cm.plasma(np.linspace(0, 1, k))
    
    for i in range(k):
        plt.plot(range(len(Primary_df.columns)), 
                kmeans.cluster_centers_[i], 
                marker='o', linewidth=2, markersize=8,
                color = colors[i],
                label=f'Cluster {i}')
    
    plt.xlabel('Features', fontsize=12)
    plt.ylabel('Scaled Value', fontsize=12)
    plt.title(f'KMeans Cluster Centers (k={k})', fontsize=14, fontweight='bold')
    plt.xticks(range(len(Primary_df.columns)), Primary_df.columns, rotation=45, ha='right')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    

# plot for conclusion
k = 5
kmeans = KMeans(n_clusters=k, max_iter=100, random_state=42)
kmeans.fit(Primary_scaled)

plt.figure(figsize=(12, 6))


colors = cm.plasma(np.linspace(0, 1, k))


for i in range(k):
    plt.plot(range(len(Primary_df.columns)), 
             kmeans.cluster_centers_[i], 
             marker='o', linewidth=2, markersize=8,
             color=colors[i],
             label=f'TV Show Grouping {i}')

plt.xlabel('TV Show Metrics', fontsize=12)
plt.ylabel('Group Average', fontsize=12)
plt.title('TV Shows Grouped By Similarity', fontsize=14, fontweight='bold')
plt.xticks(range(len(Primary_df.columns)), Primary_df.columns, rotation=45, ha='right')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
    
# -------------------------------
# KMeans Using PCA for 3D
# code adapted from Module 3 exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-3-exploration-pca-with-python-slash-sklearn?module_item_id=26140342
# -------------------------------

# instantiate PCA
My_PCA3 = PCA(n_components=3)
result = My_PCA3.fit_transform(Primary_scaled)

# build dataframe for PCA results
Primary_pca_df = pd.DataFrame(result, columns=['PC1', 'PC2', 'PC3'])

# display variance ratios for each PC
print(f"PC1: {My_PCA3.explained_variance_ratio_[0]*100:.2f}%")
print(f"PC2: {My_PCA3.explained_variance_ratio_[1]*100:.2f}%")
print(f"PC3: {My_PCA3.explained_variance_ratio_[2]*100:.2f}%")
print(f"Total: {My_PCA3.explained_variance_ratio_.sum()*100:.2f}%")

# display the PCA-transformed data (screenshot this)
print()
print("PCA-transformed data (3D):")
print(Primary_pca_df)
print(f"\nShape: {Primary_pca_df.shape}")
print(f"\nVariance explained by each component:")
print(f"PC1: {My_PCA3.explained_variance_ratio_[0]*100:.2f}%")
print(f"PC2: {My_PCA3.explained_variance_ratio_[1]*100:.2f}%")
print(f"PC3: {My_PCA3.explained_variance_ratio_[2]*100:.2f}%")
print(f"Total variance explained: {My_PCA3.explained_variance_ratio_.sum()*100:.2f}%")

# display feature loading
shape = My_PCA3.components_.shape[0]
feature_names = ['Average_Runtime', 'Rating', 'Total_Seasons', 'Total_Episodes',
                 'User_Rating', 'vote_count']

print("\nPCA Component Loading:")
components_df = pd.DataFrame(
    My_PCA3.components_,
    columns=feature_names,
    index=['PC1', 'PC2', 'PC3']
)
print()
print(components_df)

# display most important feature for each PC
most_important = [np.abs(My_PCA3.components_[i]).argmax() for i in range(shape)]
most_important_names = [feature_names[most_important[i]] for i in range(shape)]

my_dict = {'Principal Component {}'.format(i + 1): most_important_names[i] for i in range(shape)}

PCA3_df = pd.DataFrame(my_dict.items())

print()
print('Most Important Components for 3 Dimensionality: \n', PCA3_df)
print()

# create a contribution table for each feature
print("Percentage Contribution Table:")
percentage_df = pd.DataFrame()
for i in range(shape):
    abs_loadings = np.abs(My_PCA3.components_[i])
    percentages = (abs_loadings / abs_loadings.sum()) * 100
    percentage_df[f'PC{i+1} (%)'] = percentages

percentage_df.index = feature_names
print(percentage_df.round(2))

# ---------------------------
# perform KMeans on PCA data for k = [2, 4, 5]
# code adapted from Module 3 exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-3-exploration-pca-with-python-slash-sklearn?module_item_id=26140342
# ---------------------------

# calculate silhoutte score and elbow score to determine best k's to use
inertia_pca = []
sil_pca = []
kmax = 10

for k in range(2, kmax + 1):
    kmeans = KMeans(n_clusters=k, max_iter=100, random_state=42).fit(result)
    labels = kmeans.labels_
    
    # store inertia for elbow method
    inertia_pca.append(kmeans.inertia_)
    
    # calculate silhouette score
    sil_pca.append(silhouette_score(result, labels, metric='euclidean'))

# find best k from silhouette score
best_k_pca = sil_pca.index(max(sil_pca)) + 2
print(f'Best k value (PCA): {best_k_pca}')
print(f'Best silhouette score (PCA): {max(sil_pca):.3f}')

# plot elbow curve
plt.figure(figsize=(10, 6))
plt.plot(range(2, kmax + 1), inertia_pca, 'bo-', linewidth=2, markersize=8)
plt.xlabel('Number of Clusters (k)', fontsize=12)
plt.ylabel('Inertia', fontsize=12)
plt.title('Elbow Method for Optimal k (PCA Data)', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.xticks(range(2, kmax + 1))
plt.tight_layout()
plt.show()

# plot silhouette scores
plt.figure(figsize=(10, 6))
plt.plot(range(2, kmax + 1), sil_pca, 'bo-', linewidth=2, markersize=8)
plt.xlabel('Number of Clusters (k)', fontsize=12)
plt.ylabel('Silhouette Score', fontsize=12)
plt.title('Silhouette Score vs Number of Clusters (PCA Data)', fontsize=14, fontweight='bold')
plt.grid(True, alpha=0.3)
plt.xticks(range(2, kmax + 1))
plt.axvline(x=best_k_pca, color='red', linestyle='--', linewidth=2, label=f'Best k={best_k_pca}')
plt.legend()
plt.tight_layout()
plt.show()


# KMeans for k = 2
kmeans2_pca = KMeans(n_clusters=2, max_iter=100, random_state=42)
labels2_pca = kmeans2_pca.fit_predict(result)

# add cluster labels to new PCA dataframe
Primary2_pca_df = Primary_pca_df.copy()
Primary2_pca_df['Cluster'] = labels2_pca

# KMeans for k = 5
kmeans5_pca = KMeans(n_clusters=5, max_iter=100, random_state=42)
labels5_pca = kmeans5_pca.fit_predict(result)

# add cluster labels to new PCA dataframe
Primary5_pca_df = Primary_pca_df.copy()
Primary5_pca_df['Cluster'] = labels5_pca

# KMeans for k = 4
kmeans4_pca = KMeans(n_clusters=4, max_iter=100, random_state=42)
labels4_pca = kmeans4_pca.fit_predict(result)

# add cluster labels to new PCA dataframe
Primary4_pca_df = Primary_pca_df.copy()
Primary4_pca_df['Cluster'] = labels4_pca

# loop through the 3 KMeans results and plot

k_values = [2, 5, 4]
dataframes = [Primary2_pca_df, Primary5_pca_df, Primary4_pca_df]

for k, df in zip(k_values, dataframes):
    fig = plt.figure(figsize=(12, 9))
    ax = fig.add_subplot(111, projection='3d')
    
    # get colors from plasma colormap
    colors = cm.plasma(np.linspace(0, 1, k))
    
    # plot clusters
    for i in range(k):
        cluster_points = df[df['Cluster'] == i]
        ax.scatter(cluster_points['PC1'], 
                   cluster_points['PC2'], 
                   cluster_points['PC3'],
                   c=[colors[i]], 
                   label=f'Cluster {i}', 
                   s=50, 
                   alpha=0.6, 
                   edgecolors='black')
    
    ax.set_xlabel('PC1\n Most Important Component Total Seasons', fontsize=12)
    ax.set_ylabel('PC2\n Most Important Component Rating', fontsize=12)
    ax.set_zlabel('PC3\n Most Important Component Average_Runtime', fontsize=12)
    ax.set_title(f'KMeans Clustering (k={k}) - 3D PCA Visualization', 
                 fontsize=14, fontweight='bold')
    ax.legend()
    plt.tight_layout()
    plt.show()

# ------------------------------
# Part 3 Agglomerative Hierarchical Clustering using data from Part 1
# code adapted from Module 2 exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-2-exploration-hierarchical-clustering
# ------------------------------

# instantiation
TV_ClustersInit = AgglomerativeClustering(n_clusters = 5)

# perform clustering
TV_AggClusters = TV_ClustersInit.fit(Primary_scaled)
PredictedTVClustersAgg = TV_AggClusters.labels_
print(PredictedTVClustersAgg)

# plot dendrogram without truncating
plt.figure(figsize=(14, 7))
matrix = linkage(Primary_scaled, method='ward')
dendrogram(matrix)
plt.show()

# plot dendogram truncating to last 35 merges (non truncated dendrogram too large)
plt.figure(figsize=(15, 8))
dendrogram(matrix, truncate_mode = 'lastp', p = 35, show_leaf_counts = True, leaf_font_size = 9)
plt.title('Hierarchical Clustering Dendrogram (Truncated)', fontsize=14, fontweight='bold')
plt.xlabel('Cluster Size', fontsize=12)
plt.ylabel('Distance', fontsize=12)
plt.tight_layout()
plt.show()

plt.close('all')

# ------------------------------
# Linear Regression
# Week 4
#
# ------------------------------

# filter primary dataset for Multiple Linear Regression
#Primary_MLR_df = Primary_df.drop('Total Episodes', axis=1).copy()
Primary_MLR_df = Primary_df.copy()
Logr_df = Primary_df.copy()

# columsn to drop to explore critic rating vs episodes
drop_cols = ['Average Runtime', 'Total Seasons', 'User_Rating', 'vote_count']

# columns to drop for exploring vote count and user rating
drop_cols1 = ['Average Runtime', 'Total Seasons', 'Total Episodes', 'Rating']

# columns to drop to explore critic rating vs user_rating
drop_cols2 = ['Average Runtime', 'Total Seasons', 'Total Episodes', 'vote_count']
Primary_rating_df = Primary_df[['Rating', 'User_Rating']].copy()

Primary_df.drop(columns=drop_cols, inplace=True)

print("Entire TV show dataset ready for Linear Regression \n", Primary_df)

# -----------------------------
# rerun KMeans, map cluster 4 and cluster 1 to vectors, and create new dataframe of only cluster 4 and cluster 1 shows
# -----------------------------

kmeans_k5 = KMeans(n_clusters=5, max_iter=100, random_state=42)
kmeans_k5.fit(Primary_scaled)
cluster_labels = kmeans_k5.labels_


# add cluster labels to Primary_df
Primary_df['Cluster'] = cluster_labels

# filter for Cluster 4
Cluster4_df = Primary_df[Primary_df['Cluster'] == 4].copy()

# filter for Cluster 1 and save df
Cluster1_df = Primary_df[Primary_df['Cluster'] == 1].copy()

# drop the cluster column
Cluster4_df = Cluster4_df.drop('Cluster', axis=1)
Cluster1_df = Cluster1_df.drop('Cluster', axis=1)

print('Cluster 4 Dataframe, TV shows with low critic high episodes \n', Cluster4_df)
print()
print('Cluster 1 dataframe, TV shows with high critic, high user, high votes\n', Cluster1_df, '\n')

# ----------------
# LR on the entire dataset for Rating vs Episodes
# ---------------

# get X and Y data
X, Y = Primary_df[['Rating']], Primary_df['Total Episodes']

# get x and y min/max for plotting x/y axes scale
x_max=X.max()
x_min=X.min()

y_max=Y.max()
y_min=Y.min()

# split the data into training and testing data
rating_train, rating_test,episodes_train, episodes_test  = train_test_split(X, Y, test_size=0.25)
print(rating_train)
print(episodes_train)
print(type(rating_train))
print(rating_train.shape)

# instantiate and fit
EpisodesLR = LinearRegression()
EpisodesLR.fit(rating_train, episodes_train)
print(EpisodesLR.coef_)
print(EpisodesLR.intercept_)

# plot training and test data
plt.figure(5)
plt.scatter(rating_train, episodes_train, label="Training Data", color="r", alpha=.5)
plt.scatter(rating_test, episodes_test, label="Testing Data", color="g", alpha=.5)
plt.title("Plot of Training Data (red) and Testing Data (green)")
plt.show()

# test the LR model
EpisodesPred = EpisodesLR.predict(rating_test)
print("Episodes Predictions Based on Ratings \n", EpisodesPred)
print("Actual Episode Quantity \n", episodes_test.values)

# get regression metrics
print("Model R^2 Value: ", EpisodesLR.score(rating_test, episodes_test))
EpisodesEquation = f"Episodes = {EpisodesLR.coef_[0]:.3f} * Rating + {EpisodesLR.intercept_:.3f}"
print("Episodes LR Equation: ", EpisodesEquation)
print()
# set up axes values for plotting regression line
x_vals = np.linspace(x_min, x_max, 100)
y_vals = EpisodesLR.coef_[0] * x_vals + EpisodesLR.intercept_

# plot the datapoints and regression line
fig = plt.figure(figsize = (10, 5))
plt.figure(4)
plt.plot(x_vals, y_vals)
plt.scatter(rating_train, episodes_train,label="Training Data", color="blue", alpha=.6)
plt.plot(X, EpisodesLR.predict(X), color='red', linewidth=2)
plt.title("Linear Regression for Episodes Data \n Regression Line Equation: " + EpisodesEquation)
plt.xlabel("Rating")
plt.ylabel("Number of Episodes")
plt.show()


# -------------------------
# LR on Cluster 4
# -------------------------

# get X and Y data
X, Y = Cluster4_df[['Rating']], Cluster4_df['Total Episodes']

# get x and y min/max for plotting x/y axes scale
x_max=X.max()
x_min=X.min()

y_max=Y.max()
y_min=Y.min()

# split the data into training and testing data
rating_train, rating_test,episodes_train, episodes_test  = train_test_split(X, Y, test_size=0.25)
print(rating_train)
print(episodes_train)
print(type(rating_train))
print(rating_train.shape)

# instantiate and fit
EpisodesLR = LinearRegression()
EpisodesLR.fit(rating_train, episodes_train)
print(EpisodesLR.coef_)
print(EpisodesLR.intercept_)

# plot training and test data
plt.figure(6)
plt.scatter(rating_train, episodes_train, label="Training Data", color="r", alpha=.5)
plt.scatter(rating_test, episodes_test, label="Testing Data", color="g", alpha=.5)
plt.title("Plot of Training Data (red) and Testing Data (green)")
plt.show()
#plt.close('all')

# test the LR model
EpisodesPred = EpisodesLR.predict(rating_test)
print("Episodes Predictions Based on Ratings \n", EpisodesPred)
print("Actual Episode Quantity \n", episodes_test.values)

# get regression metrics
print("Cluster 4 Model R^2 Value: ", EpisodesLR.score(rating_test, episodes_test))
EpisodesEquation = f"Episodes = {EpisodesLR.coef_[0]:.3f} * Rating + {EpisodesLR.intercept_:.3f}"
print("Episodes LR Equation: ", EpisodesEquation)
print()
# set up axes values for plotting regression line
x_vals = np.linspace(x_min, x_max, 100)
y_vals = EpisodesLR.coef_[0] * x_vals + EpisodesLR.intercept_

# plot the datapoints and regression line
fig = plt.figure(figsize = (10, 5))
plt.figure(7)
plt.plot(x_vals, y_vals)
plt.scatter(rating_train, episodes_train,label="Training Data", color="blue", alpha=.6)
plt.plot(X, EpisodesLR.predict(X), color='red', linewidth=2)
plt.title("Linear Regression for Cluster 4 Episodes Data \n Regression Line Equation: " + EpisodesEquation)
plt.xlabel("Rating")
plt.ylabel("Number of Episodes")
plt.show()
# # plt.close('all')


# # -------------------------
# # LR on Cluster 1
# # -------------------------

# get X and Y data
X, Y = Cluster1_df[['Rating']], Cluster1_df['Total Episodes']

# get x and y min/max for plotting x/y axes scale
x_max=X.max()
x_min=X.min()

y_max=Y.max()
y_min=Y.min()

# split the data into training and testing data
rating_train, rating_test,episodes_train, episodes_test  = train_test_split(X, Y, test_size=0.25)
print(rating_train)
print(episodes_train)
print(type(rating_train))
print(rating_train.shape)

# instantiate and fit
EpisodesLR = LinearRegression()
EpisodesLR.fit(rating_train, episodes_train)
print(EpisodesLR.coef_)
print(EpisodesLR.intercept_)

# plot training and test data
plt.figure(8)
plt.scatter(rating_train, episodes_train, label="Training Data", color="r", alpha=.5)
plt.scatter(rating_test, episodes_test, label="Testing Data", color="g", alpha=.5)
plt.title("Plot of Training Data (red) and Testing Data (green)")
plt.show()
#plt.close('all')

# test the LR model
EpisodesPred = EpisodesLR.predict(rating_test)
print("Episodes Predictions Based on Ratings \n", EpisodesPred)
print("Actual Episode Quantity \n", episodes_test.values)

# get regression metrics
print("Cluster 1 Model R^2 Value: ", EpisodesLR.score(rating_test, episodes_test))
EpisodesEquation = f"Episodes = {EpisodesLR.coef_[0]:.3f} * Rating + {EpisodesLR.intercept_:.3f}"
print("Episodes LR Equation: ", EpisodesEquation)
print()
# set up axes values for plotting regression line
x_vals = np.linspace(x_min, x_max, 100)
y_vals = EpisodesLR.coef_[0] * x_vals + EpisodesLR.intercept_

# plot the datapoints and regression line
fig = plt.figure(figsize = (10, 5))
plt.figure(9)
plt.plot(x_vals, y_vals)
plt.scatter(rating_train, episodes_train,label="Training Data", color="blue", alpha=.6)
plt.plot(X, EpisodesLR.predict(X), color='red', linewidth=2)
plt.title("Linear Regression for Cluster 1 Episodes Data \n Regression Line Equation: " + EpisodesEquation)
plt.xlabel("Rating")
plt.ylabel("Number of Episodes")
plt.show()
# plt.close('all)


# ------------------
# Try LR on the overall dataset for Critic vs User_Rating
# -----------------


print("Entire TV show dataset ready for Linear Regression \n", Primary_rating_df)

# get X and Y data
X, Y = Primary_rating_df[['Rating']], Primary_rating_df['User_Rating']

# get x and y min/max for plotting x/y axes scale
x_max=X.max()
x_min=X.min()

y_max=Y.max()
y_min=Y.min()

# split the data into training and testing data
rating_train, rating_test,episodes_train, episodes_test  = train_test_split(X, Y, test_size=0.25)
print(rating_train)
print(episodes_train)
print(type(rating_train))
print(rating_train.shape)

# instantiate and fit
EpisodesLR = LinearRegression()
EpisodesLR.fit(rating_train, episodes_train)
print(EpisodesLR.coef_)
print(EpisodesLR.intercept_)

# plot training and test data
plt.figure(10)
plt.scatter(rating_train, episodes_train, label="Training Data", color="r", alpha=.5)
plt.scatter(rating_test, episodes_test, label="Testing Data", color="g", alpha=.5)
plt.title("Plot of Training Data (red) and Testing Data (green)")
plt.show()

# test the LR model
EpisodesPred = EpisodesLR.predict(rating_test)
print("User Ratings Predictions Based on Critic Ratings \n", EpisodesPred)
print("Actual User Rating \n", episodes_test.values)

# get regression metrics
print("Critics vs User Ratings Model R^2 Value: ", EpisodesLR.score(rating_test, episodes_test))
EpisodesEquation = f"User Rating = {EpisodesLR.coef_[0]:.3f} * Critic Rating + {EpisodesLR.intercept_:.3f}"
print("Rating LR Equation: ", EpisodesEquation)
print()
# set up axes values for plotting regression line
x_vals = np.linspace(x_min, x_max, 100)
y_vals = EpisodesLR.coef_[0] * x_vals + EpisodesLR.intercept_

# plot the datapoints and regression line
fig = plt.figure(figsize = (10, 5))
plt.figure(11)
plt.plot(x_vals, y_vals)
plt.scatter(rating_train, episodes_train,label="Training Data", color="blue", alpha=.6)
plt.plot(X, EpisodesLR.predict(X), color='red', linewidth=2)
plt.title("Linear Regression for Rating \n Regression Line Equation: " + EpisodesEquation)
plt.xlabel("Critic Rating")
plt.ylabel("User Rating")
plt.show()
#plt.close('all')

# # ----------------
# # MLR on the entire dataset for number of seasons
# # ---------------

# get X and Y data
print(Primary_MLR_df)
X = Primary_MLR_df.drop('Total Seasons', axis=1)
Y = Primary_MLR_df['Total Seasons']

# split the data into training and testing data
x_train, x_test,seasons_train, seasons_test  = train_test_split(X, Y, test_size=0.25)

print("Training X shape:", x_train.shape)
print("Feature columns:", list(X.columns))

# instantiate and fit the 5 feature model
SeasonsMLR = LinearRegression()
SeasonsMLR.fit(x_train, seasons_train)

# get coefficients, intercept, and build equation string
coefs = SeasonsMLR.coef_         
intercept = SeasonsMLR.intercept_
feature_names = list(X.columns)

equation_parts = []
for name, c in zip(feature_names, coefs):
    equation_parts.append(f"{c:+.5f} * {name}")

equation_str = "Seasons = " + " ".join(equation_parts) + f" {intercept:+.5f}"
print("\nMLR Equation:\n  ", equation_str)

# test the LR model
SeasonsPred = SeasonsMLR.predict(x_test)
print("\nSeasons Predictions Based on Features:\n", SeasonsPred)
print("\nActual Season Quantity:\n", seasons_test.values)
print("\nModel R² Value:", SeasonsMLR.score(x_test, seasons_test))
print()

# -------------------------------
# 3D visualization using the mean for 3 fixed features (Total Episodes, vote_count, User_Rating)
# -------------------------------
fixed_features  = ['Total Episodes', 'vote_count', 'User_Rating']
plot_features   = [col for col in feature_names if col not in fixed_features]

print(f"\nFixed at mean:  {fixed_features}")
print(f"Plotted on axes: {plot_features}")

feat1 = plot_features[0]
feat2 = plot_features[1]

# calculate mean for training data
train_means = x_train.mean()

# build mesh for two plotted features
feat1_range = np.linspace(X[feat1].min(), X[feat1].max(), 80)
feat2_range = np.linspace(X[feat2].min(), X[feat2].max(), 80)
feat1_grid, feat2_grid = np.meshgrid(feat1_range, feat2_range)

# create dataframe for prediction using the 5 features and mean values
grid_df = pd.DataFrame(
    np.tile(train_means.values, (feat1_grid.size, 1)),
    columns=feature_names
)
grid_df[feat1] = feat1_grid.ravel()
grid_df[feat2] = feat2_grid.ravel()

# predict Seasons over the grid using the FULL 5-feature model
Y_grid = SeasonsMLR.predict(grid_df).reshape(feat1_grid.shape)

# 3D plot
fig = plt.figure(figsize=(12, 7))
ax = fig.add_subplot(111, projection='3d')

# regression plane
surf = ax.plot_surface(feat1_grid, feat2_grid, Y_grid,
                       alpha=0.6, cmap='viridis', edgecolor='none')

# project training data onto plotted features
ax.scatter(x_train[feat1], x_train[feat2], seasons_train,
           color='blue', alpha=0.5, s=20, label='Training Data')

# test data
ax.scatter(x_test[feat1], x_test[feat2], seasons_test,
           color='red', alpha=0.7, s=30, marker='^', label='Test Data')

# labels and title
ax.set_xlabel(feat1, labelpad=10)
ax.set_ylabel(feat2, labelpad=10)
ax.set_zlabel('Total Seasons', labelpad=10)

fixed_label = ", ".join([f"{f}={train_means[f]:.2f}" for f in fixed_features])
ax.set_title(f"MLR Partial Regression Surface\n"
             f"Fixed: {fixed_label}\n\n"
             f"{equation_str}",
             fontsize=9)

ax.legend(loc='upper left')
fig.colorbar(surf, ax=ax, shrink=0.5, label='Predicted Seasons')

plt.tight_layout()
plt.show()
# plt.close('all')

# ------------------------------------
# Week 5
# Perform Logistic Regression
# code adapted from Module 5 exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-5-exploration-logistic-regression-with-python-slash-sklearn?module_item_id=26140355
# ------------------------------------

# copy Logr dataframe for Runtime analysis and Ratings analysis, preserve original. 
Runtime_df = Logr_df.copy()
Ratings_df = Logr_df.copy()
User_r_df = Logr_df.copy()

# print dataframe
print('TV Show df with Label Average Runtime \n', Runtime_df)
print()

# map True/False to Runtime for each TV show.
Runtime_df['Average Runtime'] = (Runtime_df['Average Runtime'] > 35)


# convert True/False to 1 and 0 by type conversion to int
Runtime_df['Average Runtime'] = Runtime_df['Average Runtime'].astype(int)

# print df ready for Logistic Regression
print(' TV show dataframe ready for Logistic Regression \n', Runtime_df , '\n')

# split data for training and testing
TrainingData, TestingData = train_test_split(Runtime_df, test_size=.3)

# save training labels and remove label column from training df
TrainingLabels = TrainingData["Average Runtime"]
TrainingData=TrainingData.drop(["Average Runtime"], axis=1)
print("The Training Labels are:")
print(TrainingLabels)
print()
print("The Training Data is:")
print(TrainingData)
print()

# save testing labels and remove column from testing df
TestingLabels = TestingData["Average Runtime"]
TestingData=TestingData.drop(["Average Runtime"], axis=1)
print("The Testing Labels are:")
print(TestingLabels)
print()
print("The Testing Data is:")
print(TestingData)
print()

# isntantiate Logistic Regression
tv_LR = LogisticRegression(class_weight =  'balanced', max_iter=1000)

# perform logistic regression
tvLR_model = tv_LR.fit(TrainingData, TrainingLabels)

# use model to make predictions, print predictions and print actual
TV_model_predictions = tvLR_model.predict(TestingData)
print(TV_model_predictions)
print(TestingLabels)
print()

# create confusion matrix 
tv_CM = confusion_matrix(TestingLabels, TV_model_predictions)

print(tv_CM)
print()

# create a heatmap
plt.figure(1)
sns.heatmap(tv_CM, annot=True, fmt='d', cmap="Purples")
plt.title("Confusion Matrix Heatmap for TV Show Running Time Predictions")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# print accuracy scores and confidence/probability
print("Training Accuracy: ", tvLR_model.score(TrainingData, TrainingLabels))
print("Testing Accuracy:  ", tvLR_model.score(TestingData, TestingLabels))
print()
print("Probability/Confidence of model for testing data: \n", tvLR_model.predict_proba(TestingData))
print()

# print the coefficients (weights) of each feature, define for use in equation string
print(tvLR_model.coef_)
print()
coefs = tvLR_model.coef_[0]
w1, w2, w3, w4, w5 = coefs

# print b 
print(tvLR_model.intercept_)
b = tvLR_model.intercept_[0]

# get feature names
feature_names = TrainingData.columns.tolist()

equation = (f'Runtime = {w1:.3f} * {feature_names[0]} + {w2:.3f} * {feature_names[1]} + '
    f'{w3:.4f} * {feature_names[2]} + {w4:.3f} * {feature_names[3]} + {w5:.5f} * {feature_names[4]} + {b}')

# print equation
print('Logistic Regression equation for TV Show Runtime \n', equation)



# ------------------------------------------------------
# Repeat Logistic Regression with Ratings as the "Label"
#
# ------------------------------------------------------

# print dataframe
print('TV Show df with Label Rating \n', Ratings_df)
print()

# map True/False to Rating for each TV show.
Ratings_df['Rating'] = (Ratings_df['Rating'] > 7.5)


# convert True/False to 1 and 0 by type conversion to int
Ratings_df['Rating'] = Ratings_df['Rating'].astype(int)

# print df ready for Logistic Regression
print(' TV show dataframe ready for Logistic Regression \n', Ratings_df , '\n')

# split data for training and testing
TrainingData, TestingData = train_test_split(Ratings_df, test_size=.3)

# save training labels and remove label column from training df
TrainingLabels = TrainingData["Rating"]
TrainingData=TrainingData.drop(["Rating"], axis=1)
print("The Training Labels are:")
print(TrainingLabels)
print()
print("The Training Data is:")
print(TrainingData)
print()

# save testing labels and remove column from testing df
TestingLabels = TestingData["Rating"]
TestingData=TestingData.drop(["Rating"], axis=1)
print("The Testing Labels are:")
print(TestingLabels)
print()
print("The Testing Data is:")
print(TestingData)
print()

# isntantiate Logistic Regression
tv_LR = LogisticRegression(class_weight =  'balanced', max_iter=1000)

# perform logistic regression
tvLR_model = tv_LR.fit(TrainingData, TrainingLabels)

# use model to make predictions, print predictions and print actual
TV_model_predictions = tvLR_model.predict(TestingData)
print(TV_model_predictions)
print(TestingLabels)
print()

# create confusion matrix 
tv_CM = confusion_matrix(TestingLabels, TV_model_predictions)

print(tv_CM)
print()

# create a heatmap
plt.figure(2)
sns.heatmap(tv_CM, annot=True, fmt='d', cmap="Purples")
plt.title("Confusion Matrix Heatmap for TV Show Rating Predictions")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# print accuracy scores and confidence/probability
print("Training Accuracy: ", tvLR_model.score(TrainingData, TrainingLabels))
print("Testing Accuracy:  ", tvLR_model.score(TestingData, TestingLabels))
print()
print("Probability/Confidence of model for testing data: \n", tvLR_model.predict_proba(TestingData))
print()

# print the coefficients (weights) of each feature, define for use in equation string
print(tvLR_model.coef_)
print()
coefs = tvLR_model.coef_[0]
w1, w2, w3, w4, w5 = coefs

# print b 
print(tvLR_model.intercept_)
b = tvLR_model.intercept_[0]

# get feature names
feature_names = TrainingData.columns.tolist()

equation = (f'Critic Rating = {w1:.3f} * {feature_names[0]} + {w2:.3f} * {feature_names[1]} + '
    f'{w3:.3f} * {feature_names[2]} + {w4:.3f} * {feature_names[3]} + {w5:.5f} * {feature_names[4]} + {b}')

# print equation
print('Logistic Regression equation for TV Show Rating \n', equation)


# ------------------------------------------------------
# Repeat Logistic Regression with User Ratings as the "Label"
#
# ------------------------------------------------------

# print dataframe
print('TV Show df with Label User_Rating \n', User_r_df)
print()

# map True/False to User_Rating for each TV show.
User_r_df['User_Rating'] = (User_r_df['User_Rating'] > 7.5)


# convert True/False to 1 and 0 by type conversion to int
User_r_df['User_Rating'] = User_r_df['User_Rating'].astype(int)

# print df ready for Logistic Regression
print(' TV show dataframe ready for Logistic Regression \n', User_r_df , '\n')

# split data for training and testing
TrainingData, TestingData = train_test_split(User_r_df, test_size=.3)

# save training labels and remove label column from training df
TrainingLabels = TrainingData["User_Rating"]
TrainingData=TrainingData.drop(["User_Rating"], axis=1)
print("The Training Labels are:")
print(TrainingLabels)
print("The Training Data is:")
print(TrainingData)
print()

# save testing labels and remove column from testing df
TestingLabels = TestingData["User_Rating"]
TestingData=TestingData.drop(["User_Rating"], axis=1)
print("The Testing Labels are:")
print(TestingLabels)
print("The Testing Data is:")
print(TestingData)
print()

# isntantiate Logistic Regression
tv_LR = LogisticRegression(class_weight =  'balanced', max_iter=1000)

# perform logistic regression
tvLR_model = tv_LR.fit(TrainingData, TrainingLabels)

# use model to make predictions, print predictions and print actual
TV_model_predictions = tvLR_model.predict(TestingData)
print(TV_model_predictions)
print(TestingLabels)

# create confusion matrix 
tv_CM = confusion_matrix(TestingLabels, TV_model_predictions)

print(tv_CM)
print()

# create a heatmap
plt.figure(3)
sns.heatmap(tv_CM, annot=True, fmt='d', cmap="Purples")
plt.title("Confusion Matrix Heatmap for TV Show User_Rating Predictions")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# print accuracy scores and confidence/probability
print("Training Accuracy: ", tvLR_model.score(TrainingData, TrainingLabels))
print("Testing Accuracy:  ", tvLR_model.score(TestingData, TestingLabels))
print()
print("Probability/Confidence of model for testing data: \n", tvLR_model.predict_proba(TestingData))
print()

# print the coefficients (weights) of each feature, define for use in equation string
print(tvLR_model.coef_)
print()
coefs = tvLR_model.coef_[0]
w1, w2, w3, w4, w5 = coefs

# print b 
print(tvLR_model.intercept_)
b = tvLR_model.intercept_[0]

# get feature names
feature_names = TrainingData.columns.tolist()

equation = (f'User_rating = {w1:.3f} * {feature_names[0]} + {w2:.3f} * {feature_names[1]} + '
    f'{w3:.3f} * {feature_names[2]} + {w4:.5f} * {feature_names[3]} + {w5:.3f} * {feature_names[4]} + {b}')

# print equation
print('Logistic Regression equation for TV Show User_Rating \n', equation)

# ------------------------------------------------
# Week 7
# Perform Decision Tree Classification
# code adapted from Module 6 Exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-6-exploration-concepts-in-decision-tree-classification?module_item_id=26140360
# ------------------------------------------------

# ------------------------------------------------
# Decision Tree Classification for TV Show Type
# ------------------------------------------------

plt.close('all')

# show dataframe that is prepped with Type label
print("TV show dataframe with show Type, that will be used as label\n", DTC_df)
print()

# check distribution of labels
print("Original Type distribution:")
print(DTC_df['Type'].value_counts())

# discard show Types that have less than 2 samples
type_counts = DTC_df['Type'].value_counts()
valid_types = type_counts[type_counts >= 2].index
DTC_df_filtered = DTC_df[DTC_df['Type'].isin(valid_types)]

print(f"\nRows before filtering: {len(DTC_df)}")
print(f"Rows after filtering: {len(DTC_df_filtered)}")

# split data into train/test with 70/30 and stratify for distribution of labels
TrainingData_full, TestingData_full = train_test_split(DTC_df_filtered, test_size=0.30, stratify=DTC_df_filtered['Type'], random_state=42)


# save training labels and remove label column from training df
TrainingLabels = TrainingData_full["Type"]
TrainingData = TrainingData_full.drop(["Type"], axis=1)

print("The Training Labels are:")
print(TrainingLabels)
print()
print("The Training Data is:")
print(TrainingData)
print()

# save testing labels and remove show Type column from testing df
TestingLabels = TestingData_full["Type"]
TestingData = TestingData_full.drop(["Type"], axis=1)

print("The Testing Labels are:")
print(TestingLabels)
print()
print("The Testing Data is:")
print(TestingData)
print()

# instantiate Decision Tree Classifier, limit depth for visibility
trees = DecisionTreeClassifier(max_depth=8)

# train the model
mytree = trees.fit(TrainingData, TrainingLabels)

# get feature names and class names
FeatureNames = TrainingData.columns.values
print("Feature names:", FeatureNames)
print()

ClassNames = trees.classes_
print("Class names:", ClassNames)
print()



# plot decision tree
fig = plt.figure(4, figsize=(25, 15))
MyPlot = tree.plot_tree(trees,
                       feature_names=FeatureNames,  
                       class_names=ClassNames,
                       filled=True,
                       fontsize=10)
plt.title("Decision Tree for TV Show Type Classification", fontsize=20, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# print metrics/aspects of the tree
print(f'Tree Depth: , {trees.get_depth()}')
print()
print(f'Number of features used: {trees.n_features_in_}')
print()
print(f'Feature importance for tree: {trees.feature_importances_}')


# make predictions using testing data
Prediction = trees.predict(TestingData)
print('Predictions:', Prediction)
print()

# create confusion matrix
ActualLabels = TestingLabels
PredictedLabels = Prediction
My_Conf_Mat = confusion_matrix(ActualLabels, PredictedLabels)
print("Confusion Matrix:")
print(My_Conf_Mat)
print()

# calculate and print accuracy
print("Training Accuracy: ", trees.score(TrainingData, TrainingLabels))
print("Testing Accuracy:  ", trees.score(TestingData, TestingLabels))
print()

# create confusion matrix heatmap
plt.figure(5, figsize=(10, 8))
sns.heatmap(My_Conf_Mat, annot=True, fmt='d', cmap='coolwarm',
            xticklabels=ClassNames, yticklabels=ClassNames, 
            cbar=True,
            norm=LogNorm(vmin=0.1, vmax=My_Conf_Mat.max()),
            cbar_kws={'label': 'Count (log scale)'},
            linewidths=0.5,
            linecolor='black')
            
plt.title("Confusion Matrix for TV Show Type Classification", fontsize=14, fontweight='bold')
plt.xlabel("Predicted", fontsize=12)
plt.ylabel("Actual", fontsize=12)
plt.tight_layout()
plt.show()

# ------------------------------------------------
# Decision Tree Classification for TV Show Longevity
# ------------------------------------------------


# create fresh copy for longevity prediction
DTC_Longevity_df = DTC_df.copy()  # Or whatever dataframe has all your quantitative features

# create Long_Running label
DTC_Longevity_df['Long_Running'] = (DTC_Longevity_df['Total Seasons'] >= 4).astype(int)

# drop Type, Total Seasons, and Total Episodes (avoid data leakage)
DTC_Longevity_df = DTC_Longevity_df.drop(['Type', 'Total Seasons', 'Total Episodes'], axis=1)

# show dataframe that is prepped with Long_Running label
print("TV show dataframe with Long_Running label\n", DTC_Longevity_df)
print()

# check distribution of labels
print("Long_Running distribution:")
print(DTC_Longevity_df['Long_Running'].value_counts())
print()

# split data into train/test with 70/30 and stratify for distribution of labels
TrainingData_full, TestingData_full = train_test_split(DTC_Longevity_df, test_size=0.30, 
                                                       stratify=DTC_Longevity_df['Long_Running'], 
                                                       random_state=42)

# save training labels and remove label column from training df
TrainingLabels = TrainingData_full["Long_Running"]
TrainingData = TrainingData_full.drop(["Long_Running"], axis=1)

print("The Training Labels are:")
print(TrainingLabels.value_counts())
print()
print("The Training Data is:")
print(TrainingData)
print()

# save testing labels and remove Long_Running column from testing df
TestingLabels = TestingData_full["Long_Running"]
TestingData = TestingData_full.drop(["Long_Running"], axis=1)

print("The Testing Labels are:")
print(TestingLabels.value_counts())
print()
print("The Testing Data is:")
print(TestingData)
print()

# instantiate Decision Tree Classifier, limit depth for visibility
trees = DecisionTreeClassifier(max_depth=8)

# train the model
mytree = trees.fit(TrainingData, TrainingLabels)

# get feature names and class names
FeatureNames = TrainingData.columns.values
print("Feature names:", FeatureNames)
print()

ClassNames = trees.classes_
print("Class names:", ClassNames)
print()

# plot decision tree
fig = plt.figure(1, figsize=(20, 12))
MyPlot = tree.plot_tree(trees,
                       feature_names=FeatureNames,  
                       class_names=['Short-Running', 'Long-Running'],
                       filled=True,
                       fontsize=10)
plt.title("Decision Tree for TV Show Longevity Classification", fontsize=20, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()

# print metrics/aspects of the tree
print(f'Tree Depth: {trees.get_depth()}')
print()
print(f'Number of features used: {trees.n_features_in_}')
print()
print(f'Feature importance for tree: {trees.feature_importances_}')
print()

# make predictions using testing data
Prediction = trees.predict(TestingData)
print('Predictions:', Prediction)
print()

# create confusion matrix
ActualLabels = TestingLabels
PredictedLabels = Prediction
My_Conf_Mat = confusion_matrix(ActualLabels, PredictedLabels)
print("Confusion Matrix:")
print(My_Conf_Mat)
print()

# calculate and print accuracy
print("Training Accuracy: ", trees.score(TrainingData, TrainingLabels))
print("Testing Accuracy:  ", trees.score(TestingData, TestingLabels))
print()

# create confusion matrix heatmap
plt.figure(2, figsize=(8, 6))
class_names_binary = ['Short-Running', 'Long-Running']
sns.heatmap(My_Conf_Mat, annot=True, fmt='d', cmap='RdYlGn',
            xticklabels=class_names_binary, yticklabels=class_names_binary, 
            cbar=True,
            linewidths=0.5,
            linecolor='black')
            
plt.title("Confusion Matrix for TV Show Longevity Classification", fontsize=14, fontweight='bold')
plt.xlabel("Predicted", fontsize=12)
plt.ylabel("Actual", fontsize=12)
plt.tight_layout()
plt.show()

# --------------------------------------------------------------
# Perform Naive Bayes modeling on TV show data
# code adapted from Module 7 Exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-7-exploration-bayesian-classification-with-python-slash-sklearn?module_item_id=26140367
# --------------------------------------------------------------

# ------------------------------------------------
# Create Binary Label for Show Longevity
# ------------------------------------------------

# "bin" shows into long running (1) if 4+ seasons and short-running (0) if <4 seasons
DTC_df['Long_Running'] = (DTC_df['Total Seasons'] >= 4).astype(int)

# print modified dataframe
print('TV show dataframe with shows labeled as long or short running: \n', DTC_df)

# check distribution
print("Long-Running distribution:")
print(DTC_df['Long_Running'].value_counts())
print(f"Long-Running (4+ seasons): {(DTC_df['Long_Running'] == 1).sum()}")
print(f"Short-Running (<4 seasons): {(DTC_df['Long_Running'] == 0).sum()}")
print()

# ------------------------------------------------
# Gaussian Naive Bayes
# ------------------------------------------------

# select continuous features and drop seasons/episodes since already represented by long/short
features_gaussian = ['Average Runtime', 'Rating', 'vote_average', 'vote_count']
DTC_gaussian = DTC_df[features_gaussian + ['Long_Running']].copy()

print("Gaussian NB dataset:")
print(DTC_gaussian.head())
print()

# split data 70/30
TrainingData_G_full, TestingData_G_full = train_test_split(DTC_gaussian, test_size=0.30, 
                                                            stratify=DTC_gaussian['Long_Running'], 
                                                            random_state=42)

# save training labels and remove from training data
TrainingLabels_G = TrainingData_G_full["Long_Running"]
TrainingData_G = TrainingData_G_full.drop(["Long_Running"], axis=1)

print("The Training Labels are:")
print(TrainingLabels_G.value_counts())
print()
print("The Training Data is:")
print(TrainingData_G.head())
print()
print("The Testing Data before Label Removal: \n", TestingData_G_full)

# save testing labels and remove from testing data
TestingLabels_G = TestingData_G_full["Long_Running"]
TestingData_G = TestingData_G_full.drop(["Long_Running"], axis=1)

print("The Testing Labels are:")
print(TestingLabels_G.value_counts())
print()
print("The Testing Data is:")
print(TestingData_G.head())
print()

# instantiate Gaussian NB
MyGNB = GaussianNB()

# train the model
MyGNB_Model = MyGNB.fit(TrainingData_G, TrainingLabels_G)
print(MyGNB_Model)
print()

# predict the testing data using the model
Predictions_G = MyGNB_Model.predict(TestingData_G)
print("Predictions:", Predictions_G[:20])
print()

# print the probabilities
print("The Gaussian NB Model Prediction Probabilities are:")
print(MyGNB_Model.predict_proba(TestingData_G).round(3))
print()

# confusion matrix
CM_G = confusion_matrix(TestingLabels_G, Predictions_G)
print("Confusion Matrix:")
print(CM_G)
print()

# print accuracy scores
print("Training Accuracy: ", MyGNB_Model.score(TrainingData_G, TrainingLabels_G))
print("Testing Accuracy:  ", MyGNB_Model.score(TestingData_G, TestingLabels_G))
print()

# create confusion matrix heatmap
plt.figure(6)
class_names_binary = ['Short-Running', 'Long-Running']
sns.heatmap(CM_G, annot=True, fmt='d', cmap='cividis',
            xticklabels=class_names_binary, yticklabels=class_names_binary,
            cbar=True,
            linewidths=0.5,
            linecolor='black')
plt.title("Gaussian NB - Show Longevity Confusion Matrix", fontsize=14, fontweight='bold')
plt.xlabel("Predicted", fontsize=12)
plt.ylabel("Actual", fontsize=12)
plt.tight_layout()
plt.show()

# --------------------------------------
# Create Bernoulli NB Model
#
# --------------------------------------

print(Bernoulli_df.columns)

# add long running column/label so comparison can be made to Gaussian model
Bernoulli_df['Long_Running'] = (Bernoulli_df['Total Seasons'] >= 4).astype(int)

# drop quantitative variables/columns and convert types
Bernoulli_df = Bernoulli_df[['Genres', 'Type', 'Language', 'Long_Running', 'Network']]

print("\nBernoulli_df columns:")
print(Bernoulli_df)
print('Bernoulli df types \n', Bernoulli_df.dtypes)
print()

# ---------------------------------------------------
# Modify dataframe so that each categorical value in the columns (except Long_Running)
# is represented by its own column with a binary value of 0 (not an attribute) or
# 1 (is an attribute)
# Creates a dataframe with binary variables that can be used for Bernoulli
# ---------------------------------------------------

# create column for each genre and mark 1/0. Iterate over genre list for each vector. 
genres = ['Drama', 'Comedy','Western','Kids', 'Documentary', 'Reality', 'Fantasy',
              'Soap','Action & Adventure', 'Action','Crime', 'Sci-Fi', 'Thriller',
              'Romance', 'Horror', 'Anime', 'Mystery', 'Children', 'Science-Fiction',
              'Sci-Fi & Fantasy', 'Talk','News', 'Music', 'Family']
for genre in genres:
    Bernoulli_df[f'Has_{genre}'] = Bernoulli_df['Genres'].apply(
        lambda x: 1 if isinstance(x, list) and genre in x else 0
    )

# mark 1 or 0 and create column for show types
type_dummies = pd.get_dummies(Bernoulli_df['Type'], prefix='Type').astype(int)

# mark 1 or 0 for top 5 languages
top_languages = Bernoulli_df['Language'].value_counts().head(5).index
Bernoulli_df['Language_Cat'] = Bernoulli_df['Language'].apply(
    lambda x: x if x in top_languages else 'Other')

language_dummies = pd.get_dummies(Bernoulli_df['Language_Cat'], prefix='Lang').astype(int)

# make columns and mark 1 or 0 for top 25 networks
top_networks = Bernoulli_df['Network'].value_counts().head(25).index
Bernoulli_df['Network_Cat'] = Bernoulli_df['Network'].apply(
    lambda x: x if x in top_networks else 'Other')

network_dummies = pd.get_dummies(Bernoulli_df['Network_Cat'], prefix='Net').astype(int)

# add binary featuers to dataframe
genre_cols = [f'Has_{g}' for g in genres]
bernoulli_features = Bernoulli_df[genre_cols + ['Long_Running']].join([type_dummies, language_dummies, network_dummies])

print(f'\nBernoulli features created: {bernoulli_features.shape[1] - 1} binary features + 1 label')
print('\nBernoulli dataset:')
print(bernoulli_features.head(15))
print('\nColumn names:')
print(bernoulli_features.columns.tolist())

# --------------------------------------------
# create Bernoulli NB model and confusion matrix
# --------------------------------------------

# split data 70/30
TrainingData_B_full, TestingData_B_full = train_test_split(bernoulli_features, test_size=0.30,
                                                            stratify=bernoulli_features['Long_Running'],
                                                            random_state=42)

# save training labels and remove from training data
TrainingLabels_B = TrainingData_B_full["Long_Running"]
TrainingData_B = TrainingData_B_full.drop(["Long_Running"], axis=1)

print("The Training Labels are:")
print(TrainingLabels_B.value_counts())
print()
print("The Training Data is:")
print(TrainingData_B.head())
print()

# save testing labels and remove from testing data
TestingLabels_B = TestingData_B_full["Long_Running"]
TestingData_B = TestingData_B_full.drop(["Long_Running"], axis=1)

print("The Testing Labels are:")
print(TestingLabels_B[:3])
print(TestingLabels_B.value_counts())
print()
print("The Testing Data is:")
print(TestingData_B.head())
print()

# instantiate Bernoulli NB
MyBNB = BernoulliNB()

# train the model
MyBNB_Model = MyBNB.fit(TrainingData_B, TrainingLabels_B)
print(MyBNB_Model)
print()

# predict the testing data using the model
Predictions_B = MyBNB_Model.predict(TestingData_B)
print("Predictions:", Predictions_B[:20])
print()

# print the probabilities
print("The Bernoulli NB Model Prediction Probabilities are:")
print(MyBNB_Model.predict_proba(TestingData_B).round(3))
print()

# confusion matrix
CM_B = confusion_matrix(TestingLabels_B, Predictions_B)
print("Confusion Matrix:")
print(CM_B)
print()

# print accuracy scores
print("Training Accuracy: ", MyBNB_Model.score(TrainingData_B, TrainingLabels_B))
print("Testing Accuracy:  ", MyBNB_Model.score(TestingData_B, TestingLabels_B))
print()

# create confusion matrix heatmap
plt.figure(8)
class_names_binary = ['Short-Running', 'Long-Running']
sns.heatmap(CM_B, annot=True, fmt='d', cmap='RdYlGn',
            xticklabels=class_names_binary, yticklabels=class_names_binary,
            cbar=True,
            linewidths=0.5,
            linecolor='black')
plt.title("Bernoulli NB - Show Longevity Confusion Matrix", fontsize=14, fontweight='bold')
plt.xlabel("Predicted", fontsize=12)
plt.ylabel("Actual", fontsize=12)
plt.tight_layout()
plt.show()

# ------------------------------------------------
# Week 9
# Use SVM models for TV show analysis
# code adapted from Module 8 Exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-8-exploration-svm-classification-with-sklearn-slash-python?module_item_id=26140373
# ------------------------------------------------

# close all previous visualizations
plt.close('all')

# copy gaussian dataframe from DTC
SVM_df = DTC_gaussian.copy()

# print movie dataframe to be used in SVM's
print('TV show data to be used for SVMs: \n', SVM_df)

# lists of kernal and costs for SVM model
svm_kerns = ['linear', 'poly', 'rbf']
costs = [.001, .01, .1, 500]

# split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(SVM_df.drop('Long_Running', axis=1), SVM_df['Long_Running'], test_size=0.3, random_state=42)

# scale data since the variables have widely different ranges
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# get class names for labeling confusion matrix
ClassNames = ['Long_Running', 'Short_Running']

# track plot/figure number
c = 9

print(SVM_df['Long_Running'].unique())
print(SVM_df['Long_Running'].value_counts())

# loop to iterate over kernel types, costs, and create confusion matrices
for cost in costs:
    
    # set color for CM to more easily differentiate kernel types
    # if kern == 'linear':
    #     cm_color = 'viridis'
    # elif kern == 'rbf':
    #     cm_color = 'Blues'
    # else:
    #     cm_color = 'plasma'
    
    cm_color = 'plasma'
    
    # reset degree
    d = 2
        
            
    for kern in svm_kerns:
        
        # create SVM model with specified kernel
        if kern == 'poly':
            model = SVC(kernel=kern, C=cost, degree = d)
        else:
            model = SVC(kernel=kern, C=cost)

        # fit the model to the training data
        model.fit(X_train, y_train)

        # make predictions on the test set
        y_pred = model.predict(X_test)

        # create confusion matrix
        
        plt.figure(c)
        cm = confusion_matrix(y_test, y_pred)
        disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=ClassNames)
        disp.plot(cmap=cm_color)
        plt.xlabel('Predicted Label')
        plt.ylabel('True Label')
        plt.title(f'SVM with {kern} kernel and cost {cost}, degree = {d}')
        plt.show()
        
        # print accuracy of each kernel and cost pair
        print(f"\nKernel: {kern}, Cost: {cost}, Degree: {d}")
        print(f"Accuracy: {accuracy_score(y_test, y_pred):.3f}")
        
        d += 1
        c += 1

# -----------------------------------------------------------------------
# Ensemble Methods using Stacking,AdaBoost, and RandomForest
# TV show analysis for Long Running shows
# code adapted from Module 9 Exploration
# https://canvas.oregonstate.edu/courses/2048476/pages/module-9-exploration-ensemble-methods-in-sklearn-slash-python?module_item_id=26140379
# -----------------------------------------------------------------------


# copy dataframe used for Gaussian Decision Tree Classifier
# Dataset already cleaned, prepped, and appropriate format for Ensemble Methods
ensemble_df = DTC_gaussian.copy()

# display distribution of Long_Running and short running shows
print(ensemble_df['Long_Running'].value_counts(normalize=True))

print('TV Show dataframe to be used for Ensemble Classification Models: \n', ensemble_df )

# split data into training/testing datasets with 70%30% split
Training, Testing = train_test_split(ensemble_df, test_size = 0.30, random_state=42)

# save training labels and testing labels
TrainingLabels = Training['Long_Running']
TestingLabels = Testing['Long_Running']

# drop labels
Training = Training.drop(['Long_Running'], axis = 1)
Testing = Testing.drop(['Long_Running'], axis = 1)

# array of ensemble methods to iterate over
models = ['Adaboost', 'Random Forest', 'Stacker']

# create, train, and display 3 Ensemble models
for i in range (0,3):
    
    # implement AdaBoost
    if i == 0:
        # initialize a AdaBoostClassifier
        My_Ada = AdaBoostClassifier(n_estimators=100, learning_rate = 1.0)
        
        # train and then predict Adaboost
        My_AdaBoost = My_Ada.fit(Training, TrainingLabels)
        My_prediction = My_AdaBoost.predict(Testing)
        
    # implement random forest
    elif i == 1:
        # initialize a RandomForestClassifier
        random_forest = RandomForestClassifier(n_estimators = 40, max_depth = 5)
        
        # train and then predict random forest
        random_forest.fit(Training, TrainingLabels)
        My_prediction = random_forest.predict(Testing)
        
        train_pred = random_forest.predict(Training)
        test_pred = random_forest.predict(Testing)

        print(f"Training Accuracy: {accuracy_score(TrainingLabels, train_pred):.3f}")
        print(f"Testing Accuracy: {accuracy_score(TestingLabels, test_pred):.3f}")
        
    # implement stacking
    else:
        # set models for estimators
        estimators = [ 
            ('nb', GaussianNB()), 
            ('svm', SVC(C=500, kernel='rbf', probability=True)), 
            ('rf', RandomForestClassifier(n_estimators = 100, max_depth=10)),
            ('knn', KNeighborsClassifier(n_neighbors=5))
            ]
        # initialize StackingClassifier
        stacker = StackingClassifier(estimators=estimators, final_estimator = LogisticRegression())
        
        # train and then predict stacker
        stacker = stacker.fit(Training, TrainingLabels)
        My_prediction = stacker.predict(Testing)

    # set class names for labeling confusion matrix
    ClassNames = ['Long_Running', 'Short_Running']
    
    # create confusion matrix
    plt.figure(i + 13)        
    cm = confusion_matrix(TestingLabels, My_prediction)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=ClassNames)
    disp.plot(cmap='plasma')
    plt.xlabel('Predicted Label')
    plt.ylabel('True Label')
    plt.title(f' Ensemble method with {models[i]}')
    plt.show()
    
    # print accuracy of each kernel and cost pair
    print(f"\nModel: {models[i]}")
    print(f"Accuracy: {accuracy_score(TestingLabels, My_prediction):.3f}")
    
    
