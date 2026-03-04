import pandas as pd
import sys
from kMeansClass import kMeansClass
from pathlib import Path

def main():
    arc = len(sys.argv)
    if arc != 3:
        print("Expected command line input: python kmeans.py <k> <input_file>")
        sys.exit(1)
    #take in designated k    
    k = int(sys.argv[1])
    if (k <=0):
        print("K should be a positive integer.")
    # take in input file name
    input_file = sys.argv[2]
    
    file_path = Path(input_file)
    if file_path.exists() and file_path.is_file(): # testing file for existence and file status
        kmeans = kMeansClass(input_file, k)
            #print("Data loaded to model successfully.")
        with open(kmeans.outputFile, 'r') as file:
             content = file.read()
             print(content)


main()
