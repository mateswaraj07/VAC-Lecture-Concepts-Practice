import ctypes
a="Hello"
address1=id(a)
print("Address of a:", address1)
a+=" World"
address2=id(a)
print("Address of a after modification:", address2)
# c="Hello"
# address3=id(c)
# print("Address of c:", address3)
print(f"Value stored in address1 is {ctypes.cast(address1, ctypes.py_object).value}")
print(f"Value stored in address2 is {ctypes.cast(address2, ctypes.py_object).value}")

'''
This Modification of the string variable 'a' creates a new string object in memory, 
which is why the address changes after the modification. 
Strings in Python are immutable, meaning that once they are created, they cannot be changed. 
Instead, any operation that modifies a string will create 
a new string object with a different memory address.
but when we create a new string variable 'c' with the same value as 'a',
it may point to the same memory address as 'a' if the string is interned by Python. 
'''
'''
This ctypes.cast() function is used to cast the memory address to a Python object, allowing us to retrieve the value stored at that address. 
In this case, we are using it to retrieve the values of the string objects stored at address1 and address2, which are the original and modified values of 'a', respectively.
it is important to note that using ctypes to access memory addresses directly can be risky and should be done with caution, as it can lead to undefined behavior if not used correctly.
'''