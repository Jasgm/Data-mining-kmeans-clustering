import pandas as pd
import random as rnd
import numpy as np

def load_data(filename):
    # Load data from a CSV file into a DataFrame
     return pd.read_csv(filename, delimiter=',', header=None, names=['x', 'y'], dtype={'x': int, 'y': int})
   
def calculate_distance():
    # Calculate the centroids of the clusters
    pass

def _initialize(df, k):
    # Initialize the centroids randomly
    centroids = []

    for i in range(k):
        temp = df.sample(1).values.tolist()
        centroids.append(temp[0])
    return centroids


def assign_cluster(df, centroids):
    # Assign each data point to the nearest centroid
    pass