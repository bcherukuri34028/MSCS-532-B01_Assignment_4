# Define a class to represent a Task
class Task:
    def __init__(self, task_id, priority, arrival_time, deadline):
        # Initialize task with id, priority, arrival time, and deadline
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __repr__(self):
        # Return a string representation of the Task
        return f"Task({self.task_id}, {self.priority}, {self.arrival_time}, {self.deadline})"


# Define a class for the Priority Queue, implemented as a max-heap
class PriorityQueue:
    def __init__(self):
        self.heap = []  # Initialize an empty heap

    # Function to insert a new task into the heap
    def insert(self, task):
        self.heap.append(task)  # Add task to the end of the heap
        self._heapify_up(len(self.heap) - 1)  # Maintain the heap property

    # Function to extract the task with the highest priority (max-heap)
    def extract_max(self):
        if self.is_empty():
            return None
        max_task = self.heap[0]  # Root contains the max priority task
        # Move the last task to the root and heapify down to restore heap property
        self.heap[0] = self.heap[-1]
        self.heap.pop()  # Remove the last element
        self._heapify_down(0)  # Heapify the root
        return max_task

    # Function to increase the priority of a task
    def increase_key(self, task, new_priority):
        task.priority = new_priority  # Update task priority
        index = self.heap.index(task)  # Find the index of the task in the heap
        self._heapify_up(index)  # Restore heap property by heapifying up

    # Function to decrease the priority of a task
    def decrease_key(self, task, new_priority):
        task.priority = new_priority  # Update task priority
        index = self.heap.index(task)  # Find the index of the task in the heap
        self._heapify_down(index)  # Restore heap property by heapifying down

    # Function to check if the heap is empty
    def is_empty(self):
        return len(self.heap) == 0

    # Helper function to maintain the heap property by moving a task up the heap
    def _heapify_up(self, index):
        parent_index = (index - 1) // 2  # Index of the parent node
        if index > 0 and self.heap[index].priority > self.heap[parent_index].priority:
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            self._heapify_up(parent_index)  # Recursively heapify up

    # Helper function to maintain the heap property by moving a task down the heap
    def _heapify_down(self, index):
        left_child_index = 2 * index + 1  # Left child index
        right_child_index = 2 * index + 2  # Right child index
        largest = index

        # Check if the left child is larger than the current node
        if left_child_index < len(self.heap) and self.heap[left_child_index].priority > self.heap[largest].priority:
            largest = left_child_index
        # Check if the right child is larger than the current node or left child
        if right_child_index < len(self.heap) and self.heap[right_child_index].priority > self.heap[largest].priority:
            largest = right_child_index
        # Swap and heapify down if necessary
        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._heapify_down(largest)

    # Helper function to print all tasks in the queue
    def print_queue(self):
        for task in self.heap:
            print(task)

# Testing Priority Queue implementation
if __name__ == "__main__":
    pq = PriorityQueue()
    task1 = Task(1, 5, "2023-07-01", "2023-07-10")
    task2 = Task(2, 2, "2023-07-02", "2023-07-12")
    task3 = Task(3, 3, "2023-07-03", "2023-07-15")
    task4 = Task(4, 8, "2023-07-04", "2023-07-18")

    pq.insert(task1)
    pq.insert(task2)
    pq.insert(task3)
    pq.insert(task4)

    print("Priority Queue after insertions:")
    pq.print_queue()

    max_task = pq.extract_max()
    print(f"\nTask with highest priority: {max_task}")

    pq.print_queue()
