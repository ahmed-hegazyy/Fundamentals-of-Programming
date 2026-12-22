
class node:
    def __init__(self,value):
        self.value=value
        self.next=None

class linkedlist:
    def __init__(self):
        self.head=None

    def append(self,value):
        if self.head is None:
            self.head=node(value)
        else:
            curr=self.head
            while curr.next is not None:
                curr=curr.next
            curr.next=node(value)

    def reappend(self,value):
        first_node=node(value)
        first_node.next=self.head
        self.head=first_node

    def insert(self,value,index):
        if index == 0:
          self.reappend(value)

        else:
            if self.head is None:
              raise ValueError("index out of bounds")
            
            last=self.head
            for i in range(index-1):
              if last.next is None:
                raise ValueError("index out of bounds")
              last=last.next

            new_node=node(value)
            new_node.next=last.next
            last.next=new_node

    def contains(self,value):
       last=self.head
       while last is not None:
          if last.value == value:
             return True
          last=last.next
       return False 

    def count(self):
       last=self.head
       counter=0
       while last is not None:
          counter +=1
          last=last.next
       return counter

    def delete(self,value):
       last=self.head
       if last is not None:
           if last.value == value:
              self.head=last.next
           else:
              while last.next:
                if last.next.value == value:
                  last.next=last.next.next
                  break
                last=last.next  

              
    def pop(self,index):
       if self.head is None or index < 0:
          raise ValueError("index out of bounds")
       
       if index == 0:
          self.head=self.head.next
          return 
       last =self.head
       for i in range(index-1):
          if last.next is None:
                raise ValueError("index out of bounds")
          last = last.next

       if last.next is None:
            raise ValueError("index out of bounds")
       last.next=last.next.next

    def get(self,index):
     if self.head is None or index <0:
          raise ValueError("index out of bounds")
     else:
       last=self.head
       for i in range(index):
          if last.next is None:
              raise ValueError("index out of bounds")
          last=last.next
       return last.value
       
    def __repr__(self):
      
          last=self.head
          elements=[]
          while last is not None:
             elements.append(last.value)
             last=last.next
          return str(elements)
          
                
ff=linkedlist()
ff.append(10)
ff.append(20)
ff.append(30)
ff.append(40) 
ff.reappend(100)
ff.pop(3)
ff.insert(55,1)
print(ff)
print(ff.get(3))
     
          