"""
Requirements:
    a) Create three classes: ManualTester, AutomationTester, and PerformanceTester.
    b) Each class should have a method analyze(data) that takes a NumPy array of test execution
times.
         ManualTester → prints the first 5 test execution times (data[:5]).
         AutomationTester → prints the fastest test case (data.min()).
         PerformanceTester → prints the 95th percentile execution time (np.percentile(data,
        95)).
    c) Write a function show_analysis(tester, data) that calls the analyze() method.
    d) In the main section:
         Create a NumPy array with at least 12 execution times.
         Create objects of all three tester roles.
         Call show_analysis() for each tester object.
Hints to Solve:
     Use NumPy slicing for ManualTester.
     Use np.min() for AutomationTester.
     Use np.percentile() for PerformanceTester.
     Demonstrate polymorphism by calling the same analyze() method on different objects.
"""

import numpy as np 
class ManualTester:
    def analyze(self, data: np.ndarray):
        print("First 5 test execution times:", data[:5])

class AutomationTester:
    def analyze(self, data: np.ndarray):
        print("Fastest test case execution time:", data.min())  

class PerformanceTester:
    def analyze(self, data: np.ndarray):
        print("95th percentile execution time:", np.percentile(data, 95))       

def show_analysis(tester, data):
        tester.analyze(data)

if __name__ == "__main__":
    execution_times = np.array([1.2, 3.4, 2.1, 5.6, 4.3, 6.7, 2.9, 3.3, 4.8, 5.0, 7.1, 8.2])
    
    manual_tester = ManualTester()
    automation_tester = AutomationTester()
    performance_tester = PerformanceTester()
    
    print("Manual Tester Analysis:")
    show_analysis(manual_tester, execution_times)
    
    print("\nAutomation Tester Analysis:")
    show_analysis(automation_tester, execution_times)
    
    print("\nPerformance Tester Analysis:")
    show_analysis(performance_tester, execution_times)  