# Author: Aaron Little
# Date: April 15, 2025
# Course: CS 4500 
# Language: Python 3
# IDE Used: Thonny IDE
#
# How to Compile/Run:
# --------------------
# 1. Open this file (I3.py) in the Thonny IDE.
# 2. Ensure the required .csv input files (F.csv, M1.csv, M2.csv) are in the same directory as this file.
# 3. Click the green "Run" button or press F5 to execute the program.
# 4. Follow the on-screen prompts to input a valid CSV filename when asked.
# 5. The program will create four output files:
#    - Transposed.csv
#    - Presence.csv
#    - M1plusM2.csv
#    - WhichBigger.csv
#
# This program uses only standard Python libraries: `os` and `csv`, which are included in any Python 3 installation.
#
# Program Purpose:
# ----------------
# This program reads in a matrix of non-negative integers from a CSV file provided by the user. It performs:
#   - Matrix validation (ensuring consistent row lengths, valid integers, size <= 10x10)
#   - Matrix transposition
#   - Presence matrix generation (1s and 0s)
#   - Element-wise matrix addition (M1 + M2)
#   - Matrix comparison (0 = equal, 1 = M1 > M2, 2 = M1 < M2)
# All results are saved to separate CSV files and summarized to the user via the terminal.
#
# Primary Data Structures:
# -------------------------
# - F: List of Lists of Integers (N x M matrix from user input file)
# - transposed_F: Transpose of F (M x N)
# - presence_F: Same shape as F; 1 for values > 0, 0 otherwise
# - M1, M2: Matrices read from M1.csv and M2.csv (same shape, used for addition and comparison)
# - sum_matrix: Result of M1 + M2
# - comparison_matrix: Result of element-wise comparison of M1 and M2
#
# External Files:
# ---------------
# - Input Files: User-provided CSV (F.csv), M1.csv, and M2.csv
# - Output Files: Transposed.csv, Presence.csv, M1plusM2.csv, WhichBigger.csv
#
# Notes:
# - The program runs in a loop until a valid input file (with `.csv` extension and existing in the directory) is provided.
# - The user is prompted before and after each major operation to ensure clarity and pause for viewing.import os

import os 
import csv

# Description
print("This program works with matrices stored in .csv files.")
print("It performs various operations like transposing,")
print("generating presence matrices, matrix addition,")
print("and element-wise comparison of matrices.")
input("Press ENTER to continue...")

# Function to prompt for a valid .csv file name that exists
def prompt_for_valid_csv():
    while True:
        filename = input("Enter the name of a .csv file: ").strip()
        if not filename.lower().endswith(".csv"):
            print("Error: File name must end with .csv (any capitalization).")
            continue
        if not os.path.isfile(filename):
            print("Error: File does not exist in this directory.")
            continue
        return filename

# Function to read a matrix from a CSV file
def read_matrix_from_file(filename):
    matrix = []
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            try:
                numbers = [int(x) for x in row if x.strip() != '']
                matrix.append(numbers)
            except ValueError:
                print("Error: File contains non-integer values.")
                input("Press ENTER to exit.")
                exit()
    # Check all rows have same number of columns
    row_lengths = set(len(row) for row in matrix)
    if len(row_lengths) != 1:
        print("Error: Not all rows have the same number of elements.")
        input("Press ENTER to exit.")
        exit()
    # Check for max 10x10 size
    if len(matrix) > 10 or len(matrix[0]) > 10:
        print("Error: Matrix exceeds 10x10 size limit.")
        input("Press ENTER to exit.")
        exit()
    return matrix

# Function to write a matrix to a CSV file
def write_matrix_to_file(filename, matrix):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        for row in matrix:
            writer.writerow(row)

# Function to transpose a matrix
def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

# Function to create a presence matrix
def create_presence_matrix(matrix):
    return [[1 if val > 0 else 0 for val in row] for row in matrix]

# Function to add two matrices
def matrix_add(m1, m2):
    return [[m1[i][j] + m2[i][j] for j in range(len(m1[0]))] for i in range(len(m1))]

# Function to compare two matrices
def compare_matrices(m1, m2):
    result = []
    for i in range(len(m1)):
        row = []
        for j in range(len(m1[0])):
            if m1[i][j] == m2[i][j]:
                row.append(0)
            elif m1[i][j] > m2[i][j]:
                row.append(1)
            else:
                row.append(2)
        result.append(row)
    return result

# Step 1: Prompt for a valid matrix file from user
filename = prompt_for_valid_csv()

# Step 2: Read matrix F
F = read_matrix_from_file(filename)

# Step 3: Write transpose of F to Transposed.csv
transposed_F = transpose(F)
write_matrix_to_file("Transposed.csv", transposed_F)

# Step 4: Write presence matrix of F to Presence.csv
presence_F = create_presence_matrix(F)
write_matrix_to_file("Presence.csv", presence_F)

# Step 5: Read M1.csv and M2.csv
M1 = read_matrix_from_file("M1.csv")
M2 = read_matrix_from_file("M2.csv")

# Step 6: Add M1 and M2, write to M1plusM2.csv
sum_matrix = matrix_add(M1, M2)
write_matrix_to_file("M1plusM2.csv", sum_matrix)

# Step 7: Compare M1 and M2, write to WhichBigger.csv
comparison_matrix = compare_matrices(M1, M2)
write_matrix_to_file("WhichBigger.csv", comparison_matrix)

# Step 8: End politely
print("\nAll matrix operations complete. The following files were created:")
print(" - Transposed.csv")
print(" - Presence.csv")
print(" - M1plusM2.csv")
print(" - WhichBigger.csv")
input("Press ENTER to end the program.")
