import pandas as pd

def load_data():

    matches = pd.read_csv("../data/matches.csv")
    deliveries = pd.read_csv("../data/deliveries.csv")

    return matches, deliveries


# Step 1: Check and remove null values
def remove_null_values(matches, deliveries):

    print("Null values in matches dataset:")
    print(matches.isnull().sum())

    print("\nNull values in deliveries dataset:")
    print(deliveries.isnull().sum())

    matches = matches.dropna(subset=['winner'])
    deliveries = deliveries.dropna()

    return matches, deliveries


# Step 2: Remove duplicate rows
def remove_duplicates(matches, deliveries):

    print("\nChecking duplicates...")

    print("Duplicate rows in matches:", matches.duplicated().sum())
    print("Duplicate rows in deliveries:", deliveries.duplicated().sum())

    matches = matches.drop_duplicates()
    deliveries = deliveries.drop_duplicates()

    return matches, deliveries


# Step 3: Filter the dataset
def filter_data(matches):

    # Example filtering: remove matches with no result
    filtered_matches = matches[matches['result'].notnull()]

    return filtered_matches


# Step 4: Merge datasets
def merge_data(matches, deliveries):

    merged = deliveries.merge(
        matches,
        left_on="match_id",
        right_on="id"
    )

    return merged