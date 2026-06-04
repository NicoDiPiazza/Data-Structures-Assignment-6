class HeapElement:
    """Represents an individual node inside the heap."""
    def __init__(self, data, priority: int):
        self.data = data
        self.priority = priority


class Heap:
    """Represents the max-heap data structure."""
    def __init__(self):
        """
        Initializes an empty heap.
        """
        self.heap = []

    def __del__(self):
        """
        Clears heap references if explicit cleanup is needed.
        """
        self.heap = []

    def is_empty(self) -> bool:
        """
        Returns True if the heap contains no elements, False otherwise.
        """
        # since the heap is implemented with a list, it's empty if the list is
        return len(self.heap) == 0

    def insert(self, data, priority: int) -> None:
        """
        Inserts data with a given priority and restores the heap property.
        """
        new_element = HeapElement(data, priority)
        self.heap.append(new_element)
        self._percolate_up(len(self.heap) - 1)

    def max(self):
        """
        Returns the data of the root element without removing it.
        """
        return self.heap[0].data

    def max_priority(self) -> int:
        """
        Returns the priority value of the root element.
        """
        return self.heap[0].priority

    def max_dequeue(self):
        """
        Extracts and returns the data of the root element, then restores the heap property.
        """
        output = self.max()

        self.heap[0] = self.heap[-1]# putting the last element at the root
        self.heap.pop()
        try:
            self._percolate_down(0)
        except:
            pass

        return output

    def _percolate_up(self, index: int) -> None:
        """Moves an element up the tree until it satisfies the max-heap property."""
        element = self.heap[index]
        parent_index = max((index - 1) // 2, 0)
        parent = self.heap[parent_index]
        while parent.priority < element.priority:
            self.heap[index] = parent
            self.heap[parent_index] = element
            index = parent_index
            parent_index = max((index - 1) // 2, 0)
            parent = self.heap[parent_index]

    def _percolate_down(self, index: int) -> None:
        """Moves an element down the tree until it satisfies the max-heap property."""
        # if the current priority is not larger than both children's
        # then swap with largest child
        # It really ain't pretty, but I think it works
        element = self.heap[index]
        if (2 * index) + 1 >= len(self.heap):
                return
        left_child = self.heap[(2 * index) + 1]
        if (2 * index) + 2 >= len(self.heap):
            if left_child.priority > element.priority:
                self.heap[index] = left_child
                self.heap[(2 * index) + 1] = element
                return
            else:
                return

        right_child = self.heap[(2 * index) + 2]

        while not (element.priority > left_child.priority and element.priority > right_child.priority):
            if right_child.priority >= left_child.priority:
                self.heap[(2 * index) + 2] = element
                self.heap[index] = right_child
                index = (2 * index) + 2
            else:
                self.heap[(2 * index) + 1] = element
                self.heap[index] = left_child
                index = (2 * index) + 1
            if (2 * index) + 1 >= len(self.heap):
                return
            left_child = self.heap[(2 * index) + 1]
            if (2 * index) + 2 >= len(self.heap):
                if left_child.priority > element.priority:
                    self.heap[index] = left_child
                    self.heap[(2 * index) + 1] = element
                    return
                else:
                    return
            right_child = self.heap[(2 * index) + 2]
            
