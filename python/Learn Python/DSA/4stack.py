
class node:
    def __init__(self,value):
        self.value=value
        self.next=None

class stack:
    def __init__(self):
        self.top=None
        self.size=0

    def push(self,value):
        new_node=node(value)
        new_node.next=self.top
        self.top=new_node

        self.size+=1 

    def pop(self):
        if self.top is None:
            raise ValueError("index out bounds")    
        
        pop_val=self.top.value
        self.top=self.top.next
        self.size-=1
        return pop_val
    
    def peek(self):
        if self.top is None:
          raise ValueError("index out bounds")  
        return self.top.value

    def __len__(self):
        return self.size

    def is_empty(self):
        return self.top is None

    def __repr__(self):
        items=[]
        current_top=self.top

        while current_top is not None:
           items.append(str(current_top.value))
           current_top=current_top.next

        return " , ".join(items)

stackk=stack()
stackk.push(1)
stackk.push(2)
stackk.push(3)
stackk.push(4)
stackk.push(5)
print(stackk.pop())
print(stackk)
print(stackk.is_empty())
print(stackk.__len__())