"""
Requirements:
a) Create a base class TestReport with an attribute execution_times (NumPy array).
b) In TestReport, implement methods:
    1. average_time() → returns the mean execution time.
    2. max_time() → returns the maximum execution time.
c) Create a subclass RegressionReport that inherits from TestReport.
     Add a method slow_tests(threshold) that returns all test cases taking more than the
threshold time.
d) In the main section:
     Create a NumPy array with 10 execution times.
     Create a RegressionReport object using this array.
     Display average, max, and slow tests using the implemented methods.

Hints to Solve:
     Use np.mean() and np.max() for calculations.
     Use boolean indexing in NumPy to filter slow tests, e.g., array[array > threshold].
     Use super().__init__() to pass the array to the parent class.
"""

import numpy as np
class TestReport:
    def __init__(self, execution_times: np.ndarray):
        self.execution_times = execution_times

    def average_time(self):
        return np.mean(self.execution_times)

    def max_time(self):
        return np.max(self.execution_times) 

class RegressionReport(TestReport):
    def __init__(self, execution_times: np.ndarray):
        super().__init__(execution_times)

    def slow_tests(self, threshold):
        return self.execution_times[self.execution_times > threshold]   

if __name__ == "__main__":
    execution_times = np.array([1.2, 3.4, 2.1, 5.6, 4.3, 6.7, 2.9, 3.3, 4.8, 5.0])
    report = RegressionReport(execution_times)
    
    print("Average Execution Time:", report.average_time())
    print("Maximum Execution Time:", report.max_time())
    threshold = 4.0
    print(f"Tests slower than {threshold} seconds:", report.slow_tests(threshold))