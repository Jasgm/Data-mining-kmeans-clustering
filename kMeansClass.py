import pandas as pd
import random as rnd
import numpy as np
import math
from abc import ABC, abstractmethod
from KMeansInterface import KMeansInterface

class kMeansClass(ABC):

    def __init__(self, inputFile= '', k = 0):
        self.fileName = inputFile
        self.outputFile = 'output.txt'
        self.k = k
        self.data = self.loadData(self.fileName)
        self.centroids = self.initializeCentroids()
        self.assignCluster()

    def loadData(self):
        # Load data from a CSV file into a DataFrame     
        self.data = pd.read_csv(self.fileName, delimiter=',', header=None, names=['x', 'y'], dtype={'x': float, 'y': float})
        #create cluster column for DataFrame
        self.data['cluster'] = 0
        self.data['centroid'] = 0

    def initializeCentroids(self):
        # Initialize the centroids randomly
        centroids = pd.DataFrame(columns=['x', 'y', 'cluster', 'centroid'])

        for i in range(self.k):
            temp = self.data.sample(1)
            print('temp:', temp)
            temp['cluster'] = i
            temp['centroid'] = 1
            centroids = pd.concat([centroids, temp], axis=0)
        return centroids

    def calculateCentroids(self):
        
        # Calculate the new centroids by taking the mean of all data points in each cluster
        for i in range(self.k):
            cluster_df = self.data[self.data['cluster'] == i]
            if not cluster_df.empty:
                self.centroids.loc[i, 'x'] = cluster_df['x'].mean() # set new x value of centroid to mean of cluster
                self.centroids.loc[i, 'y'] = cluster_df['y'].mean() # set new y value of centroid to mean of cluster
                self.centroids.loc[i, 'cluster'] = i # set value cluster to associated cluster
        self.centroids.loc[:, 'centroid'] = 1 # set value of centroid attribute to 1
        print('centroids calc', self.centroids)

    def assignCluster(self):
        # Assign each data point to the nearest centroid
        MAX_ITERATIONS = 100
        iteration = 0
        repeat = True
        while(repeat) and iteration < MAX_ITERATIONS:
            old_clusters = self.data['clusters'].copy() # store previous clusters to compare later for convergence
            # Convert DataFrames to NumPy arrays
            large_points = self.data[['x', 'y']].values  # Shape: (N,2)
            small_points = self.centroids[['x', 'y']].values  # Shape: (M,2)

            # Compute pairwise Euclidean distances
            distances = np.linalg.norm(large_points[:, np.newaxis, :] - small_points, axis=2)

            # Find the index of the closest point in centriods for each row in df
            closest_indices = distances.argmin(axis=1)  # Returns the index of the closest point

            # Assign the cluster index to df
            self.data['cluster'] = self.centroids.loc[closest_indices, 'cluster'].values  # Cluster label corresponds to row index in df_small
            print(self.data)
            repeat = not df['cluster'].equals(self.data['cluster'])
            iteration += 1
            if repeat: self.calculateCentroids()
        if iteration == MAX_ITERATIONS:
            print("Reached maximum iterations without convergence.")

    def outputData(self):
        self.data.to_csv(self.outputFile, sep='\t', index=False)
        print(f"Clustered data saved to {self.outputFile}")

        def visualizeClusters(self):
        
    """   
        k = len(centroids)
        for i in range(len(df)):
            max_distance = [0, 0]
            for j in range(k):
                current_distance = calculateDistance(df.loc[i,'x'], df.loc[i,'y'], centroids.loc[j,'x'], centroids.loc[j,'y'])
                max_distance[0] < current_distance ? max_distance[0] = current_distance: 
        df.loc[i, 'cluster'] = max_distance[1]
        max()  """
    
