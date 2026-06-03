#!/usr/bin/env python3

import argparse
import numpy as np
import pandas as pd
import os

# ---------------------------
# Argument parsing
# ---------------------------
parser = argparse.ArgumentParser(description="Adds two numbers")
parser.add_argument("--inputFile", type=str, required=True)
parser.add_argument("--outputfiles", type=str, required=True)

args = parser.parse_args()

# ---------------------------
# a. Takes an input file of numbers
# ---------------------------

data = pd.read_csv(args.inputFile)

# ---------------------------
# b. Calculates the sum of those numbers
# ---------------------------

sum = data['number1'] + data['number2']
data.to_csv(args.outputFile)