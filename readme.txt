__init__(): This method is a standard constructor. It only creates one attribute, the heap of the Heap object.  
That was the best name I could come up with. self.heap is a python list, meant to have HeapElement objects put inside it.  
It is blank when initialized.

__del__(): The best way I could think of to delete everything was simply a reset.  
This method resets self.heap to an empty list.

is_empty(): An empty list in python has a length of 0. If it has another length, it isn't empty.  
Therefore, returning len(self.heap) == 0 will be True if it's empty, and False if it isn't.

insert(): First, we create a HeapElement object with the correct data and priority values.  
Then, we put it on the end of the self.heap list, which is also the bottom-est, left-est element.  
Then, we percolate it up until is is where it should be.

max(): The max priority element should be the root. Therefore, returning the data of the root does the trick. (root is at index 0)  

max_priority(): The max priority element should (still) be the root. Therefore, returning the priority of the root does the trick.  

max_dequeue(): First, we store the current root for safe-keeping, since it's about to be replaced.  
Then, we replace the root (at index 0) with the last node (from index -1)  
Then we delete the last node.  
Finally, we percolate the root down till it is where it should be (assuming we can. If the list is empty, then skip this step.)  

_percolate_up(): First, we make sure to collect the parent and element objects. Then we use a while loop to repeatedly swa them,  
until the element is smaller than the parent.  

_percolate_down(): First, we check for edge cases, which occur when the heap is tiny. Then, we collect the element and its children.  
Then, we swap the element with the larger of its two children repeatedly till it is bigger than both of them.  
This is the method I'm least proud of. It's pretty messy, and it's repetitive, and has some funky math. But hey, it works! :)
