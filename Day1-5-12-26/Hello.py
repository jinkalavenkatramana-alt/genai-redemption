print("Hellow World")

#checkin which type of python vesion installed

import sys
print(sys.version)

#statement - set of instructions that perform a specific task

#for multiple instructions in a single with ';' seperator

print("Hello World") ; print("Hello World")

#end parameter used for the next print statement to be printed in the same line 
print("Hello World", end="") ; print("Hello World")

''' This is a multi-line comment '''

#variable - a name that is used to refer to a value stored in memory
#variable name should start with a letter or underscore -- a,_srinu
#variable_name = "Hello World"
#cannot be an any python keyword
#not start with a number ---- 2qa
#variable name can contain letters, numbers and underscores---- a,a2,_a3
#variables are case sensitive ----a,A,

# global variable - a variable that is defined outside of a function and can be accessed from anywhere in the code
# we can create the global variable inside a function using the global keyword
# local variable - a variable that is defined inside a function and can only be accessed within that function   

x=10 #global variable
def my_function():
    #global x #global variable
    x=20 #local variable
    print("Local variable:",x)
my_function()
print("Global variable:",x)


#Data Types
'''
Text Type:	str
Numeric Types:	int, float, complex
Sequence Types:	list, tuple, range
Mapping Type:	dict
Set Types:	set, frozenset
Boolean Type:	bool
Binary Types:	bytes, bytearray, memoryview
None Type:	NoneType

'''
'''
# **Python data types – Detailed explanation**

These are Python's built-in data types used for handling unique collections, logical conditions, binary data and the absence of values.

| Category | Data type    | Mutable           | Purpose                            |
| -------- | ------------ | ----------------- | ---------------------------------- |
| Set      | `set`        | Yes               | Store unique elements              |
| Set      | `frozenset`  | No                | Store immutable unique elements    |
| Boolean  | `bool`       | No                | Represent True or False            |
| Binary   | `bytes`      | No                | Store immutable binary data        |
| Binary   | `bytearray`  | Yes               | Store modifiable binary data       |
| Binary   | `memoryview` | Depends on source | Access binary data without copying |
| None     | `NoneType`   | No                | Represent the absence of a value   |

**Mutable:** Can be modified after creation.

**Immutable:** Cannot be modified after creation.

## **1. Set Type –&#x20;**`set`

A set is an unordered, mutable collection of unique elements.

### **Example**

```
numbers = {10, 20, 30, 20, 10}print(numbers)print(type(numbers))
```

**Possible output:**

```
{10, 20, 30}<class 'set'>
```

How a set removes duplicates

10

20

30

~~20~~

~~10~~

**10**

**20**

**30**

Only unique elements are retained.

### **Properties**

- Does not allow duplicate elements.
- Does not support indexing or slicing.
- Does not guarantee element order.
- Allows adding and removing elements.
- Elements must be hashable.

### **Set methods**

```
numbers = {10, 20, 30}numbers.add(40)numbers.remove(20)numbers.discard(50)print(numbers)
```

Possible output:

```
{10, 30, 40}
```

### **Set operations**

UnionIntersectionDifferenceSym. diff

A = {1, 2, 3}\
B = {3, 4, 5}

A | B

# **{1, 2, 3, 4, 5}**

All unique elements from both sets.

### **Real-world use case**

Removing duplicate email addresses, IP addresses, usernames or product IDs.

```
ips = ["192.168.1.1", "192.168.1.2", "192.168.1.1"]unique_ips = set(ips)print(unique_ips)
```

**Important interview point:** An empty set is created using `set()`, not `{}`.

```
a = set()  # Empty setb = {}     # Empty dictionary
```

## **2. Frozen Set –&#x20;**`frozenset`

A frozenset is an immutable version of a set. Once created, its elements cannot be added, removed or modified.

### **Example**

```
numbers = frozenset([10, 20, 30, 20])print(numbers)print(type(numbers))
```

Output:

```
frozenset({10, 20, 30})<class 'frozenset'>
```

### **What happens if we modify it?**

```
numbers.add(40)
```

Output:

```
AttributeError: 'frozenset' object has no attribute 'add'
```

### **Set vs Frozenset**

| Feature             | set | frozenset |
| ------------------- | --- | --------- |
| Mutable             | Yes | No        |
| Duplicates          | No  | No        |
| Indexing            | No  | No        |
| Add/remove elements | Yes | No        |
| Set operations      | Yes | Yes       |
| Hashable            | No  | Yes       |
| Dictionary key      | No  | Yes       |

### **Real-world use case**

Representing fixed collections of permissions or configuration values.

```
permissions = frozenset(["read", "write", "execute"])print("read" in permissions)
```

Output:

```
True
```

## **3. Boolean Type –&#x20;**`bool`

A Boolean represents a logical value. It has only two possible values:

- `True`
- `False`

### **Example**

```
is_logged_in = Trueis_admin = Falseprint(type(is_logged_in))
```

Output:

```
<class 'bool'>
```

### **Comparison operators**

```
print(10 > 5)    # Trueprint(10 < 5)    # Falseprint(10 == 10)  # Trueprint(10 != 10)  # False
```

### **Boolean logical operators**

### **Interactive Boolean simulator**

Variable A

TrueFalse

Variable B

TrueFalse

**A and B**

Both must be True

False

**A or B**

At least one must be True

True

**not A**

Reverses the Boolean value

False

**A ^ B**

Exactly one must be True

True

### **Truthy and Falsy values**

Python can convert other data types into Boolean values using `bool()`.

| Falsy values         | Truthy values           |
| -------------------- | ----------------------- |
| `bool(0)` → False    | `bool(1)` → True        |
| `bool(0.0)` → False  | `bool(10.5)` → True     |
| `bool("")` → False   | `bool("Python")` → True |
| `bool([])` → False   | `bool([1, 2])` → True   |
| `bool({})` → False   | `bool({"a": 1})` → True |
| `bool(None)` → False | `bool(-10)` → True      |

### **Interesting interview question**

```
print(bool("False"))print(True + True)print(True + False)
```

Output:

```
True21
```

A non-empty string is truthy. Also, `bool` is a subclass of `int` in Python, where `True` behaves numerically as `1` and `False` as `0`.

## **4. Binary Type –&#x20;**`bytes`

Bytes is an immutable sequence of integers ranging from 0 to 255, representing binary data.

It is commonly used for images, videos, network communication, encryption and file processing.

### **Example**

```
data = b"Hello"print(data)print(type(data))print(data[0])
```

Output:

```
b'Hello'<class 'bytes'>72
```

### **How bytes represent characters**

### **String to bytes – Encoding**

```
text = "Hello"data = text.encode("utf-8")print(data)
```

Output:

```
b'Hello'
```

iframe

### **Bytes to string – Decoding**

```
data = b"Hello"text = data.decode("utf-8")print(text)
```

Output:

```
Hello
```

### **Why is bytes immutable?**

```
data = b"Hello"data[0] = 74
```

Output:

```
TypeError: 'bytes' object does not support item assignment
```

## **5. Binary Type –&#x20;**`bytearray`

A bytearray is a mutable version of bytes. It allows modifying binary data after creation.

### **Example**

```
data = bytearray(b"Hello")print(data)data[0] = 74print(data)
```

Output:

```
bytearray(b'Hello')bytearray(b'Jello')
```

Here, `74` represents the ASCII value of `J`.

Before modification

**H**

**e**

**l**

**l**

**o**

&#x20;`data[0] = 74`

After modification

**J**

**e**

**l**

**l**

**o**

### **Common methods**

```
data = bytearray(b"ABC")data.append(68)data.extend(b"EF")data.remove(65)print(data)
```

Output:

```
bytearray(b'BCDEF')
```

### **Real-world use case**

Modifying network packets, binary files, image buffers and data received from hardware devices.

## **6. Binary Type –&#x20;**`memoryview`

A memoryview allows you to access the underlying buffer of another object without copying its data.

It is particularly useful when working with large amounts of binary data efficiently.

### **Example**

```
data = bytearray(b"Hello")view = memoryview(data)print(view[0])
```

Output:

```
72
```

### **Modifying through memoryview**

```
data = bytearray(b"Hello")view = memoryview(data)view[0] = 74print(data)
```

Output:

```
bytearray(b'Jello')
```

The original data changes because the memoryview accesses the same underlying buffer.

Two objects accessing the same data buffer. No separate copy of the binary data is created.

### **Binary types comparison**

| Feature                      | bytes             | bytearray            | memoryview              |
| ---------------------------- | ----------------- | -------------------- | ----------------------- |
| Mutable                      | No                | Yes                  | Depends on source       |
| Stores binary data           | Yes               | Yes                  | Views existing data     |
| Indexing                     | Yes               | Yes                  | Yes                     |
| Slicing                      | Yes               | Yes                  | Yes                     |
| Slice shares original buffer | No                | No                   | Yes                     |
| Primary purpose              | Fixed binary data | Editable binary data | Efficient buffer access |

**Interview point:** A memoryview created from `bytes` is read-only, whereas a memoryview created from a `bytearray` is writable.

## **7. None Type –&#x20;**`NoneType`

`None` represents the absence of a value. It is the only instance of the `NoneType` data type.

### **Example**

```
result = Noneprint(result)print(type(result))
```

Output:

```
None<class 'NoneType'>
```

### **Checking None**

```
result = Noneif result is None:    print("No value available")
```

Output:

```
No value available
```

### **Functions without return statements**

```
def greet():    print("Hello")result = greet()print(result)
```

Output:

```
HelloNone
```

When a function does not explicitly return a value, Python automatically returns `None`.

### **None vs False vs Zero**

| Value   | Data type | Meaning            |
| ------- | --------- | ------------------ |
| `None`  | NoneType  | Absence of a value |
| `False` | bool      | Logical false      |
| `0`     | int       | Numerical zero     |
| `""`    | str       | Empty string       |
| `[]`    | list      | Empty list         |

Although all these values are falsy, they are not identical.

```
print(None == False)  # Falseprint(None == 0)      # Falseprint(bool(None))     # False
```

**Best practice:** Use `is None` instead of `== None` when checking for None.

## **Practice questions**

### **Python knowledge test**

4 / 7 answered

1\. Which creates an empty set?

{}

set()

[]

()

Correct! {} creates an empty dictionary. set() creates an empty set.

2\. Which type is immutable and stores unique elements?

set

list

frozenset

bytearray

Correct! A frozenset is an immutable collection of unique elements.

3\. What is the output of bool('False')?

False

True

None

Error

Correct! Any non-empty string is truthy.

4\. What is the output of b'ABC'[0]?

A

b'A'

65

0

Correct! Indexing bytes returns an integer. The ASCII value of A is 65.

5\. Which type accesses binary data without copying its underlying buffer?

bytes

str

bytearray

memoryview

6\. What does a function without a return statement return?

0

False

None

Error

7\. Which is the recommended way to check for None?

x == 0

x is None

x == False

x is False

Reset quiz

## **Quick revision**

| Data type    | Remember it as                     |
| ------------ | ---------------------------------- |
| `set`        | Unique and editable                |
| `frozenset`  | Unique and fixed                   |
| `bool`       | True or False                      |
| `bytes`      | Fixed binary data                  |
| `bytearray`  | Editable binary data               |
| `memoryview` | Binary data access without copying |
| `NoneType`   | Absence of a value                 |

'''


#Type Casting - explicit conversion one to another data type by 
cc="sdfd"
a=int()
print("Type Casting:",a)
# Type Conversion - implicit conversion one to another data type by python interpreter automatically

aa=11
b=2.3
print("Type Conversion",aa+b) # implicit conversion of int to float

#strings

sentence = "This is a string"
if 'ax' in sentence:
    print("Yes, 'a' is present in the sentence")

else:
    print("No, 'ax' is not present in the sentence")

# a = input("enter a word:")
# if a == a[::-1]:
#     print("Yes, it is a palindrome")

#string mofying methods

#upper() - converts all characters to uppercase
#lower() - converts all characters to lowercase
#strip() - removes any whitespace from the beginning or the end 
#split() - splits the string into a list where each word is a list item
#replace() - replaces a string with another string

sting = " Hello.World"
print(sting.upper())  # Output: HELLO WORLD
print(sting.lower())  # Output: hello world
print(sting.strip())  # Output: Hello World
print(sting.split("."))  # Output: ['Hello', 'World']
print(sting.replace("Hello", "Hi"))  # Output: Hi World
print(sting.replace("Hello", "Hi").upper())  # Output: HI WORLD

#F-Strings
print("Hello, my name is {} and I am {} years old.".format("John", 30))
name = "John"
age = 30
print(f"Hello, my name is {'name'} and I am {age} years old.")

#join is used for the to make a string from the list of strings with a separator
languages = ["Python", "Java", "SQL"]
print("-".join(languages))

#find() method is used to find the index of the first occurrence of a substring in a string. If the substring is not found, it returns -1.
text = "Python"
print(text.find("t"))  # Output: 2

#index() method is used to find the index of the first occurrence of a substring in a string. If the substring is not found, it raises a ValueError.
text = "Python"
print(text.index("t"))  # Output: 2
#print(text.index("z"))  # Raises ValueError: substring not found

#boolean() method is used to convert a value to a boolean (True or False). It returns True for non-empty values and False for empty values.

print(bool(False))
print(bool(None))
print(bool(0))
print(bool(""))
print(bool(()))
print(bool([]))
print(bool({}))

print(bool("Hello"))

# Python Operators

# Arithmetic Operators  ----- +, -, *, /, %, **, //
# Logical Operators     ----- and, or, not
# Comparison Operators  ----- ==, !=, >, <, >=, <=
# Assignment Operators  ----- =, +=, -=, *=, /=, %=, **=, //=, &=, |=, ^=, <<=, >>=, @=, :=
# Ternary Operator      ----- value_if_true if condition else value_if_false
# Identity Operators    ----- is, is not
# Membership Operators  ----- in, not in
# Bitwise Operators     ----- &, |, ^, ~, <<, >>
# Matrix Multiplication ----- @

#ternary operator - conditional expression
age = 20
res= "adult" if age>= 18 else "minor"
print(res)

#inner ternary operator
gender="gj"
res2='male' if gender=='md' else "female" if gender=='pk' else "gojja" if gender=='gj' else "not defined"
print(res2)

#not operator - used to reverse the logical state of its operand. If a condition is true, then not operator will make it false.

x=True
print(not x)  # Output: False

z=10
print(not(z<15 and z>5))  # Output: False


# Bitwise Operators Table
print("+----------+-------------------+--------------+")
print("| Operator | Remember          | Example      |")
print("+----------+-------------------+--------------+")
print("| &        | Both are 1        | 10 & 6 = 2   |")
print("| |        | At least one is 1 | 10 | 6 = 14  |")
print("| ^        | Both are different| 10 ^ 6 = 12  |")
print("| ~        | -(x + 1)          | ~10 = -11    |")
print("| <<       | x * (2 ** n)      | 10 << 2 = 40 |")
print("| >>       | x // (2 ** n)     | 10 >> 2 = 2  |")
print("+----------+-------------------+--------------+")

#operators precedence - order of operations

# Python Operator Precedence (Highest to Lowest)

# 01. Parentheses          ----- ()
# 02. Exponentiation       ----- **
# 03. Unary Operators      ----- +x, -x, ~x
# 04. Multiplication       ----- *, /, //, %, @
# 05. Addition/Subtraction ----- +, -
# 06. Bitwise Shift        ----- <<, >>
# 07. Bitwise AND          ----- &
# 08. Bitwise XOR          ----- ^
# 09. Bitwise OR           ----- |
# 10. Comparison           ----- ==, !=, >, <, >=, <=
#     Identity             ----- is, is not
#     Membership           ----- in, not in
# 11. Logical NOT          ----- not
# 12. Logical AND          ----- and
# 13. Logical OR           ----- or
# 14. Ternary Operator     ----- if ... else
# 15. Lambda Expression    ----- lambda
# 16. Walrus Operator      ----- :=

# Python Collections (Arrays)

# There are four collection data types in the Python programming language:

# List is a collection which is ordered and changeable. Allows duplicate members.
# Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
# Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# Dictionary is a collection which is ordered** and changeable. No duplicate members.


#List - ordered, changeable, allows duplicates
my_list = [1, 2, 3, 4, 5]
print(my_list[1])

if 7 in my_list:
    print("Yes, 7 is in the list")
else:
    print("No, 7 is not in the list")

# #reversing a list
# my_list.reverse()
# print(my_list)

#reversing a list using slicing
print("list reversed using slicing:",my_list[::-1])

mylist = [1, 2, 3,  3, 4, 5]
mylist.insert(2, 10)  # Insert 10 at index 2
print(mylist)  # Output: [1, 2, 10, 3, 4, 5]            

mylist.remove(3)  # Remove the first occurrence of 3
print(mylist)  # Output: [1, 2, 10, 4, 5]

mylist.pop(1)  # Remove the element at index 1
print(mylist)  # Output: [1, 10, 4, 5

mylist.sort()  # Sort the list in ascending order
print(mylist)  # Output: [1, 4, 5, 10]

mylist.sort(reverse=True)  # Sort the list in descending order
mylist.append(6)  # Add 6 to the end of the list
print(mylist)  # Output: [10, 6, 5, 4, 1]

myliist2 = [1, 2, 3]
mylist.extend(myliist2)  # Extend mylist with elements from myliist
print(mylist)  # Output: [10, 6, 5, 4, 1, 1, 2, 3]

mylist.remove(1)  # Remove the first occurrence of 1
print(mylist)  # Output: [10, 6, 5, 4

mylist.pop()  # Remove the last element
print(mylist)  # Output: [10, 6, 5, 4]

del mylist[0]  # Delete the element at index 0
print(mylist)  # Output: [6, 5, 4]

# clear used to remove all elements from the list

for i in range(5):
    mylist.append(i)
    print(mylist)


for i in range(len(mylist)):
    print(mylist[i])


#list comprehension - a concise way to create lists
squared_numbers = [x**2 for x in range(10)]
print(squared_numbers)  # Output: [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

remove_duplicates = list(set(mylist))
print(remove_duplicates)  # Output: [1, 2, 3, 4     

numbers = [1, 2, 3, 4, 5]
res=[x for x in numbers if x%2==0]
print(res)  # Output: [2, 4]

words=["hello", "world", "python"]
new_list=[x for x in words if "o" in x]
print(new_list)  # Output: ['hello', 'world']

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
resss=[x for x in fruits if x!="banana"]
print(resss)  # Output: ['apple', 'cherry', 'kiwi', 'mango']

list1 = [1, 2, 3]
newwlist=[x for x in list1 if x>-1]
print(newwlist)  # Output: [1, 2, 3]

uppering=[x.upper() for x in fruits]
print(uppering)  # Output: ['APPLE', 'BANANA', 'CHERRY

makelist=['hello' for x in fruits]
print(makelist)  # Output: ['hello', 'hello', 'hello', '

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)

fruits.sort
print(fruits)
fruits.sort(reverse=True)
print(fruits)


#list copy - shallow copy and deep copy
shallow_copy = fruits.copy()
print(shallow_copy)  # Output: ['apple', 'banana', 'cherry', 'kiwi', 'mango']

#lisst joins

l1=["a", "b", "c"]
l2=[1, 2, 3]
for i in l1:
    l2.append(i)
print(l2)  # Output: [1, 2, 3, 'a', 'b', 'c']   

print(list(zip(l1, l2)))  # Output: [('a', 1), ('b', 2), ('c', 3)]

l1.extend(l2)
print(l1)  # Output: ['a', 'b', 'c', 1, 2, 3]

print(l1.count(1))  # Output: 1


# Method	Description
# append()	Adds an element at the end of the list
# clear()	Removes all the elements from the list
# copy()	Returns a copy of the list
# count()	Returns the number of elements with the specified value
# extend()	Add the elements of a list (or any iterable), to the end of the current list
# index()	Returns the index of the first element with the specified value
# insert()	Adds an element at the specified position
# pop()	Removes the element at the specified position
# remove()	Removes the item with the specified value
# reverse()	Reverses the order of the list
# sort()	Sorts the list

#Tuple is a collection which is ordered and unchangeable. Allows duplicate members.

tup=(1, 2, 3, 4, 5)
print(tup[1])  # Output: 2

#updating a tuple is not possible as it is immutable. However, you can convert it to a list, make changes, and convert it back to a tuple.

tup_list = list(tup)
tup_list[0] = 10  # Update the first element
tup = tuple(tup_list)  # Convert back to tuple
print(tup)  # Output: (10, 2, 3, 4

#del tup  # Delete the entire tuple
#print(tup)  # This will raise a NameError since the tuple no longer exists

#tuple packing and unpacking
# Packing means assigning multiple values to a single variable, while unpacking means extracting those values into separate variables.

#packing
fruits = ("apple", "banana", "cherry")
# Unpacking 
(a, b, c) = fruits
print(a)  # Output: apple
print(b)  # Output: banana
print(c)  # Output: cherry

#using * to unpack remaining values into a list
fruits = ("apple", "banana", "cherry", "kiwi", "mango")
(a, b, *c) = fruits
print(a)  # Output: apple
print(b)  # Output: banana
print(c)  # Output: ['cherry', 'kiwi', 'mango']

example_tuple = (1, 2, 3, 4, 5)
for i in range(len(example_tuple)):
    print(example_tuple[i], end=" ")  # Output: 1 2 3 4 5


i=0
while i<len(example_tuple):
    print(example_tuple[i], end=" ")  # Output: 1 2 3 4 5
    i+=1

new_tuple = (1, 2, 3, 4, 5)
makeitdounle=new_tuple * 2
print(makeitdounle)  # Output: (1, 2, 3

#tuple methods
print(example_tuple.count(3))  # Output: 1
print(example_tuple.index(3))  # Output: 2

#A set is a collection which is unordered, unchangeable*, and unindexed.

set1 = {1, 2, 3, 4, 5,1,2,3,True,0,False}   #True is considered as 1 and False is considered as 0
print(set1)  # Output: {1, 2, 3, 4

set2=set((1,2,3,4,5,6,7,8,9))
print(set2)  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9}

print(22 in set2)  # Output: False

#To add items from another set into the current set, use the update() method.
set1.update(set2)
print(set1)  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9}

set1.update([10, 11, 12])
print(set1)  # Output: {1, 2, 3, 4

#remove,pop,del,clear methods
set1.remove(1)  # Removes 1 from the set

#pop() method removes and returns an arbitrary element from the set. Since sets are unordered, you cannot predict which element will be removed.
removed_element = set1.pop()
print("Removed element:", removed_element)  # Output: Removed element: (some element from the set)

#del set1  # Deletes the entire set
#print(set1)  # This will raise a NameError since the set no longer exists

clear_set = set1.clear()  # Removes all elements from the set
print(clear_set)  # Output: set() (an empty set)    

#set operations - union, intersection, difference, symmetric difference
setA = {1, 2, 3, 4, 5}
setB = {4, 5, 6, 7, 8}
set_union = setA.union(setB)
print("Union:", set_union)  # Output: Union: {1, 2,

set_intersection = setA.intersection(setB)
print("Intersection:", set_intersection)  # Output: Intersection: {4, 5

set_difference=setA.difference(setB)
print(set_difference)

set_difference=setA.symmetric_difference_update(setB) #updates the new in the exiting set insted of creating new one
print(set_difference)

# frozenset is an immutable version of a set.
# Like sets, it contains unique, unordered, unchangeable elements.

x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))

a = frozenset([1, 2, 3, 4])
b = frozenset([3, 4, 5, 6])

# Frozenset Methods

print(a.copy())                   # frozenset({1, 2, 3, 4})
print(a.difference(b))            # frozenset({1, 2})
print(a.intersection(b))          # frozenset({3, 4})
print(a.isdisjoint(b))            # False
print(a.issubset(b))              # False
print(a.issuperset(b))            # False
print(a.symmetric_difference(b))  # frozenset({1, 2, 5, 6})
print(a.union(b))                 # frozenset({1, 2, 3, 4, 5, 6})

# Frozenset Shortcut Operators

print(a - b)   # Difference           -> frozenset({1, 2})
print(a & b)   # Intersection         -> frozenset({3, 4})
print(a ^ b)   # Symmetric Difference -> frozenset({1, 2, 5, 6})
print(a | b)   # Union                -> frozenset({1, 2, 3, 4, 5, 6})
print(a <= b)  # Subset               -> False
print(a < b)   # Proper Subset        -> False
print(a >= b)  # Superset             -> False
print(a > b)   # Proper Superset      -> False

# Set Methods

# Python has a set of built-in methods that you can use on sets.

# Method	Shortcut	Description
# add()	 	Adds an element to the set
# clear()	 	Removes all the elements from the set
# copy()	 	Returns a copy of the set
# difference()	-	Returns a set containing the difference between two or more sets
# difference_update()	-=	Removes the items in this set that are also included in another, specified set
# discard()	 	Remove the specified item
# intersection()	&	Returns a set, that is the intersection of two other sets
# intersection_update()	&=	Removes the items in this set that are not present in other, specified set(s)
# isdisjoint()	 	Returns True if NO items of this set is present in another set
# issubset()	<=	Returns True if all items of this set is present in another set
#  	<	Returns True if all items of this set is present in another, larger set
# issuperset()	>=	Returns True if all items of another set is present in this set
#  	>	Returns True if all items of another, smaller set is present in this set
# pop()	 	Removes an element from the set
# remove()	 	Removes the specified element
# symmetric_difference()	^	Returns a set with the symmetric differences of two sets
# symmetric_difference_update()	^=	Inserts the symmetric differences from this set and another
# union()	|	Return a set containing the union of sets
# update()	|=	Update the set with the union of this set and others

#Dictionary 
#Dictionaries are used to store data values in key:value pairs.
# Dictionary is ordered,changable, and not allow duplicates

mydict={"apple":4,"banana":9,"mango":10}
print(mydict)
print(type(mydict))

dict2=dict(name="ram",age=10,clas="+2")
print(dict2)

print(len(dict2))

#accessing

print(dict2["name"])
x=dict2.get("name")
print(x)

print(dict2.keys())

dict2.update({"name2": "kojjidi"})
print(dict2)

x=dict2.values()
print(x)

dict2["color"]="pinkk"

dict2.update({"color":"Binkk"})
dict2.pop("color")
dict2.popitem()

del dict2["name"] #del also uses for deleting dict,clear for the clearing values
print(dict2)

thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict.keys():
  print(x)


child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}

print(myfamily)

#nested dict values getting

myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

print(myfamily["child2"]["name"])

# Method	Description
# clear()	Removes all the elements from the dictionary
# copy()	Returns a copy of the dictionary
# fromkeys()	Returns a dictionary with the specified keys and value
# get()	Returns the value of the specified key
# items()	Returns a list containing a tuple for each key value pair
# keys()	Returns a list containing the dictionary's keys
# pop()	Removes the element with the specified key
# popitem()	Removes the last inserted key-value pair
# setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# update()	Updates the dictionary with the specified key-value pairs
# values()	Returns a list of all the values in the dictionary

a=0
b=0

if a>b:
    print("a is bigger")
elif a==b and a and b >0 :
    print("eqal")
elif (a and b)==0:
    print("both are zeros")
else:
    print("b is bigger")

print(a) if a > b else print("boyh are zeros") if (a and b)==0 else print(b)

bigger=a if a>b else b
print(bigger)

temp=30
rain=False
week=True

if(temp<40 and not rain) or week:
    print("got to movie")

marks=1

#nested if
if marks>90:
    if marks>95:
        print("excellent")
    else:
        print("a+")
elif marks>80:
    print("a")
elif marks>70:
    print("b")
elif marks>60:
    print("c")
else:
    print("fail")

age=34
if age <12:
    pass
else:
    print("have it ")

#match case

day=7

match day:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
      print("thursday")
    case 5:
      print("friday")
    case _:
        print("weekend")
        
#while loops

p=10
i=0
while i<p:
    print(i)
    i+=1
else:
    print("no longer less")

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x,y)

#function
def sum2(num1,num2):
    res=num1+num2
    return res
print(sum2(1,2))

def job(num1,num2):
    res=f'my job is {num1} and {num2} Lpa'
    return res
print(job("fde",200))

#arguements-defined in fuction creating 
#parameters- sending valuses in fucntion calling

#positinal arguements:sending values as positions with respect defining

def positional(dog,cat):
    res=f'animals are {dog} and {cat}'
    return res
print(positional(1,2))

#keyword arguements

def positional(dog,cat):
    res=f'animals are {dog} and {cat}'
    return res
print(positional(dog="dog",cat="cat"))

#**args and **kwars

def argss(*kids):
    print("first element",kids[0])
    print("first element",kids[1])
argss('venakr','gani')

def total(*nums):
    total=0
    for n in nums:
        total+=n
    return total

print(total(1,3,4,5,6))

def my_function(**kid):

  print("His first name is " + kid["fname"])
  print("His last name is " + kid["lname"])

my_function(fname = "Tobias", lname = "Refsnes")

#decorators- adds extra behaviour to the exting function without chaging original one 
# takes function as input and generate new function

def myfunction(fun):
    def makeupper():
        return fun().upper()
    return makeupper

@myfunction
def doit():
    return "hai mow"
print(doit())

@myfunction
def doit2():
    return "hai mow"
print(doit2())


#lambda functions
#arguements:expression
x=lambda a:a+10
print(x(5))

liist=[1,2,3,4,5]
doubled=list(map(lambda x:x*2,liist))
print(doubled)

#recursion-a functional by it self is called recursion

def recurse(n):
    if n<0:
        print("done")
    else:
        print(n)
        recurse(n-1)
recurse(10)

#factorial

def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
print(fact(6))

#fabinacci

def febi(n):
    if n<=1:
        return n
    else:
      return febi(n-1)+febi(n-2)
print(febi(5))



def totla(n):
    if len(n)==0:
        return 0
    else:        
        return n[0]+totla(n[1:])
mylist=[1,2,3,4]
print(totla(mylist))

#Generators are functions that can pause and resume their execution.

def large_sequence(n):
  for i in range(n):
    yield i

# This doesn't create a million numbers in memory
gen = large_sequence(1000000)
print(next(gen))
print(next(gen))
print(next(gen))

def echo_generator():
  while True:
    received = yield
    print("Received:", received)

gen = echo_generator()
next(gen) # Prime the generator
gen.send("Hello")
gen.send("World")

def my_gen():
  try:
    yield 1
    yield 2
    yield 3
  finally:
    print("Generator closed")

gen = my_gen()
print(next(gen))
gen.close()


# array methods

# Method	Description
# append()	Adds an element at the end of the list
# clear()	Removes all the elements from the list
# copy()	Returns a copy of the list
# count()	Returns the number of elements with the specified value
# extend()	Add the elements of a list (or any iterable), to the end of the current list
# index()	Returns the index of the first element with the specified value
# insert()	Adds an element at the specified position
# pop()	Removes the element at the specified position
# remove()	Removes the first item with the specified value
# reverse()	Reverses the order of the list
# sort()	Sorts the list

# The try block lets you test a block of code for errors.
# The except block lets you handle the error.
# The else block lets you execute code when there is no error.
# The finally block lets you execute code, regardless of the result of the try- and except blocks.

#The try block will generate an error, because x is not defined:

try:
    print(undefined_variable)
except NameError:
    print("Variable x is not defined")

try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")

  #The finally block gets executed no matter if the try block raises any errors or not:

try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")

# x = -1

# if x < 0:
#   raise Exception("Sorry, no numbers below zero")

quantity = 3
itemno = 567
price = 49
myorder = "I want {} pieces of item number {} for {:.2f} dollars."
print(myorder.format(quantity, itemno, price))

import cowsay

cowsay.cow("Good Mooooorning!")