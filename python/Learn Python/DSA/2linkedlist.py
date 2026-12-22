
class SingleLinkedList:
    
    def __init__(self, val, next=None):
               self.val = val
               self.next = next
       
    def __str__(self):
      return str(self.val)
          
    def display(self):

      curr=self
      while curr:
       print(curr)
       curr=curr.next

    def displayTheList(self):
      curr=self
      elements=[]
      while curr:
         elements.append(str(curr.val))
         curr=curr.next
      print(" -> ".join(elements))

       
    def searchTheNodeValue(self, val):
        curr = self
        while curr:
            if curr.val == val:
                return True
            curr = curr.next
        return False


Head =SingleLinkedList(1)
A=SingleLinkedList(2)
B=SingleLinkedList(3)
C=SingleLinkedList(4)

Head.next=A
A.next=B
B.next=C

print(Head) # o(1)
print("="*30)

Head.displayTheList()  # o(n)
print("="*30)

Head.display()  # o(n)
print("="*30)

print(Head.searchTheNodeValue(9))  # o(n)
print("="*30)

