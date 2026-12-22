
class node:
    def __init__(self,value):
        self.value=value
        self.next=None

class Queue:
    def __init__(self):
        self.front=None
        self.rare=None
        self.size=0

    def Enqueue(self,value):
        new_node=node(value)
        if self.front is None:
            self.front=self.rare=new_node
        else:
            self.rare.next=new_node
            self.rare=new_node

        self.size += 1

    def Dequeue(self):
        if self.front is None:
            raise ValueError("index out of bounded")
        dequevlaue=self.front.value
        self.front=self.front.next

        if self.front is None:
            self.rare = None
        self.size -= 1
        return dequevlaue
    
    def __len__(self):
        return self.size

    def is_empty(self):
        return self.front is None

    def peek(self):
        if self.front is not None:
         return self.front.value
        else:
          ValueError("index out of bounded")


    def __repr__(self):
        elements=[]
        current_element=self.front

        while current_element is not None:
            elements.append(str(current_element.value))
            current_element=current_element.next

        return ' , '.join(elements)

queue=Queue()
queue.Enqueue(1)
queue.Enqueue(2)
queue.Enqueue(3)
queue.Enqueue(4)
print(queue.Dequeue())  
print(queue)
print(queue.is_empty())
print(queue.__len__())
print(queue.peek())

