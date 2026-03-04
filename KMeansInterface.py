from abc import ABC, abstractmethod

class KMeansInterface(ABC):
    
    @abstractmethod
    def __init__(self, fileName= '', k = 0):
        pass
    @abstractmethod
    def loadData(self):
        pass

    @abstractmethod
    def initializeCentroids(self):
        pass
    @abstractmethod
    def calculateCentroids(self):
        pass
    @abstractmethod
    def assign_cluster(self):
        pass
    @abstractmethod
    def outputData(self):
        pass
