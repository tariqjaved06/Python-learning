#Method to find length
x=[7,9,0,24,54,6]   #in some cases we donot tell the length of list these cases are user input
y=[8,0,3]
print(len(x))

# method to find the value on which index which value stored
index=x.index(9)

print(index)

# use of extend(it means combining the list)
x.extend(y)
print(x)