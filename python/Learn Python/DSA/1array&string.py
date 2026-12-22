
a=[1,2,4,7]
a.append(3) #o(1)
print(a)  
print("#"*30)

a.pop()
print(a)  #o(1)
print("#"*30)

a[0]=9  #o(1)
print(a)
print("#"*30)

a.insert(4,5) # o(n)
print(a)
print("#"*30)

if 4 in a: # o(n)
    print(True)  

print("#"*30)

print(len(a)) # o(n)
print("#"*30)

                            #   string   #
d="hello" 

b="f"+d  #o(n)
print(b)
print("#"*30)

print(b[0])  #o(1)
print("#"*30)

print(len(b))  #o(n)
print("#"*30)

if "e" in b:  #o(n)
    print(True)