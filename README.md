
# README: Heap Data Structures Implementation, Analysis, and Applications

## Overview

This project implements and analyzes two fundamental heap data structure applications: **Heapsort** and **Priority Queue**. Heapsort is a sorting algorithm based on the max-heap structure, and the priority queue is implemented using a max-heap for efficient task management based on priority.

## Files

1. `heapsort.py` - Implements the Heapsort algorithm.
2. `priority_queue.py` - Implements the Priority Queue using a max-heap.

## How to Run the Code

### Prerequisites
Make sure Python 3.x is installed on your system. You can download and install Python from the [official website](https://www.python.org/downloads/).

### Running Heapsort

To run the Heapsort implementation, follow these steps:

1. Open a command prompt or terminal.
2. Navigate to the directory containing `heapsort.py`.
3. Run the following command:
   ```bash
   python heapsort.py
   ```

This will print the original array, followed by the sorted array using the Heapsort algorithm.

### Running Priority Queue

To run the Priority Queue implementation, follow these steps:

1. Open a command prompt or terminal.
2. Navigate to the directory containing `priority_queue.py`.
3. Run the following command:
   ```bash
   python priority_queue.py
   ```

This will display the tasks after insertion, followed by the task with the highest priority being extracted.

## Summary of Findings

1. **Heapsort**:
   - Heapsort works efficiently with O(n log n) time complexity in the worst, average, and best cases.
   - It is an in-place sorting algorithm, with a space complexity of O(1).
   - The algorithm was tested on an array, and it successfully sorted the array from the largest to the smallest.

2. **Priority Queue**:
   - The priority queue was implemented using a max-heap where tasks are prioritized based on their priority values.
   - Operations such as insertion, extraction, and priority adjustment (increase/decrease) all perform efficiently with a time complexity of O(log n).
   - This structure is highly suitable for scheduling tasks in real-time systems, ensuring efficient task management based on dynamic priorities.
