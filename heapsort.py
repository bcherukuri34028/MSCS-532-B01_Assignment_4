# Define a class for Heapsort algorithm
class HeapSort:
    def __init__(self):
        pass

    # Function to maintain the max-heap property (heapify)
    def heapify(self, arr, n, i):
        largest = i  # Initialize largest as root
        left = 2 * i + 1  # Left child index
        right = 2 * i + 2  # Right child index

        # Check if left child is larger than root
        if left < n and arr[left] > arr[largest]:
            largest = left

        # Check if right child is larger than root or left child
        if right < n and arr[right] > arr[largest]:
            largest = right

        # If largest is not root, swap and heapify the affected subtree
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]  # Swap
            self.heapify(arr, n, largest)  # Recursively heapify the affected subtree

    # Function to perform heapsort on an array
    def heapsort(self, arr):
        n = len(arr)

        # Build the max-heap
        for i in range(n // 2 - 1, -1, -1):
            self.heapify(arr, n, i)

        # Extract elements from the heap one by one
        for i in range(n - 1, 0, -1):
            arr[i], arr[0] = arr[0], arr[i]  # Swap the root (maximum element) with the last element
            self.heapify(arr, i, 0)  # Heapify the root to restore heap property

    # Helper function to print the array
    def print_array(self, arr):
        for i in range(len(arr)):
            print(arr[i], end=" ")
        print()


# Testing Heapsort implementation
if __name__ == "__main__":
    arr = [12, 11, 13, 5, 6, 7]
    hs = HeapSort()
    print("Original array:")
    hs.print_array(arr)

    hs.heapsort(arr)
    print("Sorted array using Heapsort:")
    hs.print_array(arr)
