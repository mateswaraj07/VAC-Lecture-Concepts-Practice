a="Hello"
address1=id(a)
print("Address of a:", address1)
a+=" World"
address2=id(a)
print("Address of a after modification:", address2)
c="Hello"
address3=id(c)
print("Address of c:", address3)

'''
This Modification of the string variable 'a' creates a new string object in memory, 
which is why the address changes after the modification. 
Strings in Python are immutable, meaning that once they are created, they cannot be changed. 
Instead, any operation that modifies a string will create 
a new string object with a different memory address.
but when we create a new string variable 'c' with the same value as 'a',
it may point to the same memory address as 'a' if the string is interned by Python. 
'''