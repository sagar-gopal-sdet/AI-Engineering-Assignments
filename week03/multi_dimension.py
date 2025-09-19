"""
ou are analyzing execution durations (in seconds) for 50 automated test cases across 5 cycles.
a) Generate synthetic data using NumPy:
 Create a 5x50 matrix (5 cycles × 50 tests) with random execution times between 5 and
50 seconds.
b) Perform the following analyses:
1. Statistical Analysis
o Calculate the average execution time per cycle.
o Identify the test case with the maximum execution time in the entire dataset.
o Find the standard deviation of execution times for each cycle to measure
consistency.
2. Slicing Operations
o Extract the first 10 test execution times from Cycle 1.
o Extract the last 5 test execution times from Cycle 5.
o Extract every alternate test from Cycle 3.
3. Arithmetic Operations
o Perform element-wise addition and subtraction between Cycle 1 and Cycle 2.
o Perform element-wise multiplication and division between Cycle 4 and Cycle 5.
4. Power Functions
o Square and cube all execution times.
o Apply a square root transformation on the dataset.
o Apply logarithmic transformation (np.log(array+1)) to normalize skewed data.
5. Copy Operations
o Create a shallow copy of the dataset and modify one cycle. Observe if the original
changes.
o Create a deep copy using .copy() and modify it. Confirm the original remains
unchanged.
6. Filtering with Conditions
o Extract all test cases in Cycle 2 that take more than 30 seconds.
o Identify tests that consistently (in every cycle) take more than 25 seconds.
o
o Replace all execution times below 10 seconds with 10 (minimum thresholding).
Hints :
 Use np.random.randint(5, 51, size=(5, 50)) to generate the dataset.
 Use slicing (array[start:end:step]) for extracting subsets.
 Use +, -, *, / directly on NumPy arrays for arithmetic.
 Use np.power(), np.sqrt(), and np.log() for transformations.
 Use .view() for shallow copy and .copy() for deep copy.
 Use boolean indexing for filtering: array[array > 30].
"""

import numpy as np
# Generate synthetic data
execution_times = np.random.randint(5, 51, size=(5, 50))
print("Execution Times (5 cycles x 50 tests):\n", execution_times)
# 1. Statistical Analysis
# Average execution time per cycle
average_per_cycle = np.mean(execution_times, axis=1)
print("\nAverage Execution Time per Cycle:\n", average_per_cycle)
# Test case with maximum execution time in the entire dataset
max_execution_time = np.max(execution_times)
print("\nMaximum Execution Time in the Dataset:", max_execution_time)
# Standard deviation of execution times for each cycle
std_dev_per_cycle = np.std(execution_times, axis=1)
print("\nStandard Deviation of Execution Times per Cycle:\n", std_dev_per_cycle)
# 2. Slicing Operations
# First 10 test execution times from Cycle 1
first_10_cycle_1 = execution_times[0, :10]
print("\nFirst 10 Test Execution Times from Cycle 1:\n", first_10_cycle_1)
# Last 5 test execution times from Cycle 5
last_5_cycle_5 = execution_times[4, -5:]
print("\nLast 5 Test Execution Times from Cycle 5:\n", last_5_cycle_5)
# Every alternate test from Cycle 3
alternate_tests_cycle_3 = execution_times[2, ::2]
print("\nEvery Alternate Test from Cycle 3:\n", alternate_tests_cycle_3)
# 3. Arithmetic Operations
# Element-wise addition and subtraction between Cycle 1 and Cycle 2
addition_cycle_1_2 = execution_times[0] + execution_times[1]
subtraction_cycle_1_2 = execution_times[0] - execution_times[1]
print("\nElement-wise Addition between Cycle 1 and Cycle 2:\n", addition_cycle_1_2)
print("\nElement-wise Subtraction between Cycle 1 and Cycle 2:\n", subtraction_cycle_1_2)
# Element-wise multiplication and division between Cycle 4 and Cycle 5
multiplication_cycle_4_5 = execution_times[3] * execution_times[4]
division_cycle_4_5 = execution_times[3] / execution_times[4]
print("\nElement-wise Multiplication between Cycle 4 and Cycle 5:\n", multiplication_cycle_4_5)
print("\nElement-wise Division between Cycle 4 and Cycle 5:\n", division_cycle_4_5)
# 4. Power Functions
# Square and cube all execution times
squared_times = np.power(execution_times, 2)
cubed_times = np.power(execution_times, 3)
print("\nSquared Execution Times:\n", squared_times)
print("\nCubed Execution Times:\n", cubed_times)
# Square root transformation on the dataset
sqrt_times = np.sqrt(execution_times)
print("\nSquare Root Transformation of Execution Times:\n", sqrt_times)
# Logarithmic transformation to normalize skewed data
log_times = np.log(execution_times + 1)
print("\nLogarithmic Transformation of Execution Times:\n", log_times)
# 5. Copy Operations
# Shallow copy of the dataset
shallow_copy = execution_times.view()
shallow_copy[0, 0] = 99  # Modify one cycle
print("\nShallow Copy Modified (Cycle 1, Test 1 set to 99):\n", shallow_copy)
print("\nOriginal Dataset after Shallow Copy Modification:\n", execution_times)
# Deep copy of the dataset
deep_copy = execution_times.copy()
deep_copy[0, 0] = 88  # Modify deep copy
print("\nDeep Copy Modified (Cycle 1, Test 1 set to 88):\n", deep_copy)
print("\nOriginal Dataset after Deep Copy Modification:\n", execution_times)
# 6. Filtering with Conditions
# Extract all test cases in Cycle 2 that take more than 30 seconds
tests_above_30_cycle_2 = execution_times[1, execution_times[1] > 30]
print("\nTest Cases in Cycle 2 Taking More Than 30 Seconds:\n", tests_above_30_cycle_2)
# Identify tests that consistently (in every cycle  ) take more than 25 seconds
consistent_above_25 = np.all(execution_times > 25, axis=0)
tests_consistently_above_25 = np.where(consistent_above_25)[0]
print("\nTests Consistently Taking More Than 25 Seconds Across All Cycles:\n", tests_consistently_above_25)
# Replace all execution times below 10 seconds with 10 (minimum thresholding)
thresholded_times = np.where(execution_times < 10, 10, execution_times)
print("\nExecution Times after Minimum Thresholding (Below 10 set to 10):\n", thresholded_times)    
