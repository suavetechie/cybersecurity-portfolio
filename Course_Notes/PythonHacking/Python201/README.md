# Python 201 For Hackers

**Notes for the Python 201 For Hackers Course:**

## Topics:

1. [Python 201](#Python-201)
1. [OOP](#OOP)
1. [Windows API](#Windows-API)
1. [Extending Python](#Extending-Python)
1. [Project 1 - Remote DLL Injection](remote_dll_injection.py)
1. [Project 2 - Process Creation & Shellcode Execution](proc_shellcode.py)
1. [Project 3 - Keylogging a System](keylogger.py)
1. [Project 4 - Buffer Overflow](buffer_overflow.py)
1. [Project 5 - Encrypted Bind Shell](encrypted_bind_shell.py)

<br>

## Python 201

1. [Decorators](#decorators)
2. [Generators](#generators)
3. [Serialization](#serialization)
4. [Closures](#closures)

### Decorators

* Decorators - used to wrap another function to extend behavior of wrapped function without modifying it.

```py
from datetime import datetime
import time

def logger(func):
  def wrapper():
    print("-"*50)
    print("Execution started at {}".format(datetime.today().strftime("%H:%M:%S")))
    # print timestamp before function is called

    func()
    
    print("Execution completed at {}".format(datetime.today().strftime("%H:%M:%S")))
    print("-"*50)
    # print timestamp after function is called
  return wrapper

# name of decorator function should be placed with @ symbol
# directly above function to be wrapped

@logger
def demo_function():
  print("Executing a task")
  time.sleep(3)
  print("Task completed")

demo_function()

# first, the timestamp is printed
# then the message from demo_function() is printed
# after 3 seconds, the message followed by timestamp is printed

# instead of using the @ symbol
# we can also directly call it using
# logger(demo_function())
```

* We can also pass arguments to decorators.

```py
from datetime import datetime
import time

def logger_args(func):
  def wrapper(*args, **kwargs):
    print("-"*50)
    print("Execution started at {}".format(datetime.today().strftime("%H:%M:%S")))

    func(*args, **kwargs)
    # pass the arguments to the wrapped function
    
    print("Execution completed at {}".format(datetime.today().strftime("%H:%M:%S")))
    print("-"*50)
  return wrapper

@logger_args
def demo_function_args(sleep_time):
  print("Executing task")
  time.sleep(sleep_time)
  print("Completed task")

demo_function_args(1)
demo_function_args(2)
demo_function_args(3)
# all functions are executed
```

### Generators

* Generator - function that returns an iterator using the keyword ```yield``` instead of ```return```.

* While ```return``` exits the function, ```yield``` pauses the function and saves the state of variables.

* When the generator function is called, it does not execute the function body immediately; it returns a generator object that can be iterated over to produce the values.

```py
def gen_demo():
  n = 1
  yield n

  n += 1
  yield n

  n += 1
  yield n

test = gen_demo()
print(test)
# prints generator object address

print(next(test))
# 1
# prints the next item from the iterator

print(next(test))
# 2

print(next(test))
# 3

# if we call the next() function once more
# we get a StopIteration error

test2 = gen_demo()
for a in test2:
  print(a)
  # 1
  # 2
  # 3

```

* We can also create generator functions with loops.

```py
def xor_static_key(a):
  key = 0x5
  for i in a:
    yield chr(ord(i) ^ key)

for i in xor_static_key("test")
  print(i)
  # prints test XOR with 0x5 key
```

* Similar to lambda functions, anonymous generators are supported.

```py
xor_static_key_demo = (chr(ord(i) ^ 0x5) for i in "test")
# parentheses instead of square brackets

print(xor_static_key_demo)
# prints generator object

for i in xor_static_key_demo:
  print(i)
  # iterate through iterator
```

### Serialization

* Data serialization is the process of converting structured data to a format that allows storage of data.

* Serialization can be reversed to recover its original structure; it's called deserialization.

```py
import pickle
# library for serialization as example

things = {"apple": 1, "banana": 20, "carrot": 50}

serialized = pickle.dumps(things)
print(serialized)
# prints serialized data, in binary

things_v2 = pickle.loads(serialized)
print(things_v2)
# prints deserialized data
# the original dictionary

# we can save the serialized version to a file
# wb refers to write binary
with open("things.pickle", "wb") as handle:
  pickle.dump(things, handle)

# to load the serialized file by deserializing
with open("things.pickle", "rb") as handle:
  things_v3 = pickle.load(handle)

print(things_v3)
# prints the same dictionary
```

### Closures

* Closure - nested function that allows to access variables of outer function, even after outer function is closed.

* Usually, in nested functions, the inner function has access to variables defined in the outer function.

```py
def print_out(a):
  print("Outer: {}".format(a))

  def print_in():
    print("\tInner: {}".format(a))
  
  print_in()

print_out("test")

# this prints both Outer and Inner message
# nested functions
```

```py
# using closures

def print_out(a):
  print("Outer: {}".format(a))

  def print_in():
    print("\tInner: {}".format(a))
  
  return print_in
  # here, we are not calling closure function (inner function) directly

test2 = print_out("test")

# if we call print_out("test")
# only Outer function message is printed

# even if we delete the function here, closure function will work
del print_out

test2()
# prints both Outer and Inner functions
# it remembers the value, even after executing and deleting the function
```

<br>

# OOP

1. [Intro](#intro)
2. [Classes and Objects](#classes-and-objects)
3. [Inheritance](#inheritance)
4. [Encapsulation](#encapsulation)
5. [Polymorphism](#polymorphism)
6. [Operator Overloading](#operator-overloading)
7. [Class Decorators](#class-decorators)

### Intro

* Object Oriented Programming groups variables & methods.

* OOP structures software into reusable blueprints (classes), which can create objects.

* These classes contain data (attributes), and functions (methods) to modify the data.

* Advantages of OOP:

  * Model & group complex data in reusable way
  * Leverage existing structures (inheritance)
  * Enables class-specific behavior (polymorphism)
  * Secure & protect attributes & methods (encapsulation)
  * Extendible & modular (overloading)

### Classes and Objects

```py
class Person:
  'Person base class'
  # above line is a class documentation string 

  # class attribute
  # shared by all objects
  wants_to_hack = True

  # to define instance of object
  # method which takes self arg as reference to object
  # invoked automatically whenever object initiated

  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  # user-defined method
  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.age))
  
  def birthday(self):
    self.age += 1

# create instance of class
bob = Person("bob", 30)
alice = Person("alice", 20)

print(bob)
print(alice)
# prints Person objects

print(bob.name)
print(alice.age)
# prints attribute values of objects

# we also have class-specific functions

print(hasattr(bob, "age"))
# checks if the object has the attribute mentioned
# this returns True

print(getattr(bob, "name"))
# returns attribute value for object

setattr(bob, "house", 2)
# set attribute for object, creates attribute if it does not exist

print(getattr(bob, "house"))

delattr(bob, "house")
# deletes attribute
# if we try to access it now, we get AttributeError

# we can use the user-defined methods

bob.print_name()
alice.print_age()
# each object calls the function with their own attributes

bob.age = 31
bob.print_age()
# 31

bob.birthday()
bob.print_age()
# 32

# check class attributes
print(Person.wants_to_hack)
print(alice.wants_to_hack)
# both print True

# changes made to class attributes change it for all objects
# but it is not true the other way around

# we have special built-in attributes for all classes
print(Person.__dict__)
# prints namespace dictionary

print(Person.__doc__)
# prints "Person base class", the class documentation string

# we can use del to delete the attributes, objects or classes

del bob.name
# bob.print_name() throws AttributeError

del Person
# delete the class
print(alice.name)
# this prints the name even though we have deleted the class
# but we cannot create a new object now
```

### Inheritance

* Inheritance is used to create a new class derived from a parent class by avoiding redundancy.

```py
# base or parent class
class Person:
  'Person base class'
  wants_to_hack = True

  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.age))
  
  def birthday(self):
    self.age += 1

# derived or child class
class Hacker(Person):
  def __init__(self, name, age, cves):
    super().__init__(name, age)
    # super() refers to base class
    self.cves = cves
  
  def print_name(self):
    print("My name is {} and I have {} CVEs".format(self.name, self.cves))
  
  def total_cves(self):
    return self.cves

bob = Person("bob", 30)
alice = Hacker("alice", 20, 5)

bob.print_name()
alice.print_name()
# different outputs

bob.birthday()
alice.birthday()
# the child class has access to all attributes and methods of parent class
# but it is not true the other way around

bob.print_age()
# 31
alice.print_age()
# 21

print(alice.total_cves())
# 5
# print(bob.total_cves()) throws AttributeError

print(issubclass(Hacker, Person))
# True
print(issubclass(Person, Hacker))
# False

print(isinstance(bob, Person))
# True
print(isinstance(bob, Hacker))
# False
print(isinstance(alice, Person))
# True
print(isinstance(alice, Hacker))
# True
```

### Encapsulation

* Encapsulation - restricting access using OOP.

```py
class Person:
  'Person base class'
  wants_to_hack = True

  def __init__(self, name, age):
    self.name = name
    self.__age = age
    # underscores added to protect the variable

  # to interact with internalised variables in encapsulation
  # we can use getters and setters

  def get_age(self):
    return self.__age
  
  def set_age(self, age):
    self.__age = age

  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.__age))
  
  def birthday(self):
    self.__age += 1

bob = Person("bob", 30)
# print(bob.age) throws AttributeError
# print(bob.__age) too throws AttributeError

print(bob.get_age())
# 30
bob.set_age(31)
print(bob.get_age())
# 31
bob.birthday()
print(bob.get_age())
# 32

print(bob.__dict__)
# prints all attributes and values, including the private ones
# this shows that the private attribute is named as _Person__age
# so encapsulation is not reliable for security

bob._Person__age = 50
print(bob.get_age())
# 50
```

### Polymorphism

* Polymorphism - using a common interface multiple times, like using the same function with different types of arguments.

```py
class Person:
  'Person base class'
  wants_to_hack = True

  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.age))
  
  def birthday(self):
    self.age += 1

class Hacker(Person):
  def __init__(self, name, age, cves):
    super().__init__(name, age)
    self.cves = cves
  
  def print_name(self):
    print("My name is {} and I have {} CVEs".format(self.name, self.cves))
  
  def total_cves(self):
    return self.cves

bob = Person("bob", 30)
alice = Hacker("alice", 25, 10)
people = [bob, alice]

for person in people:
  person.print_name()
  print(type(person))
# we are using the same function
# but it gives different outputs

def obj_dump(object):
  object.print_name()
  print(object.age)
  object.birthday()
  print(object.age)
  print(object.__class__.__name__)
# using the same function

obj_dump(bob)
obj_dump(alice)
```

### Operator Overloading

```py
class Person:
  'Person base class'
  wants_to_hack = True

  def __init__(self, name, age):
    self.name = name
    self.age = age
  
  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.age))
  
  def birthday(self):
    self.age += 1

  # inbuilt function for printing class object
  # inbuilt functions denoted by underscores before and after name
  def __str__(self):
    return "My name is {} and I am {} years old".format(self.name, self.age)
  
  # returns object that represents sum of two objects
  def __add__(self, other):
    # other refers to another instance of the class
    return self.age + other.age

bob = Person("bob", 30)
alice = Person("alice", 25)

print(bob)
# by default, this prints out the class object and its address in memory
# but due to __str__
# this prints the custom message

print(bob + alice)
print(alice + bob)
# both print 55

# we can implement multiple dunder methods
# using other operators
```

### Class Decorators

```py
class Person:
  'Person base class'
  wants_to_hack = True

  def __init__(self, name, age):
    self.name = name
    self.__age = age

  def get_age(self):
    return self.__age
  
  def set_age(self, age):
    self.__age = age

  # we can use property decorators
  # the method is called as a property
  @property
  def age(self):
    return self.__age

  # property functions can also include setters and deleters
  @age.setter
  def age(self, age):
    self.__age = age
  
  @age.deleter
  def age(self):
    del self.__age

  # we can use class method decorators
  # this bounds to the class, not the object
  @classmethod
  def wants_to(cls):
    return cls.wants_to_hack
  
  # class method decorator
  # to create instances of class
  @classmethod
  def bob_factory(cls):
    return cls("bob", 30)
  
  # static method decorators
  # allow us to define static methods
  # these methods cannot access class attributes and per-instance attributes
  # these methods do not take any parameters
  @staticmethod
  def static_print():
    print("Static message")

  def print_name(self):
    print("My name is {}".format(self.name))

  def print_age(self):
    print("My age is {}".format(self.__age))
  
  def birthday(self):
    self.__age += 1

bob = Person("bob", 30)
# by default, print(bob.age) throws Attribute Error
# after using property decorators, it would work

print(bob.age)
# 30

# after using property getters, setters and deleters
bob.age = 50
print(bob.age)
# 50

# del bob.age would delete the attribute

print(Person.wants_to())
# True

# use class method decorators to create more instances
bob1 = Person.bob_factory()
bob2 = Person.bob_factory()

bob1.print_name()
bob2.print_name()

# static methods can be called by the class as well as its instances
Person.static_print()
bob2.static_print()
# prints the same output
```

<br>

## Windows API

1. [C Data Types and Structures](#c-data-types-and-structures)
1. [Interfacing with Windows API](#interfacing-with-windows-api)
1. [Undocumented API Calls](#undocumented-api-calls)
1. [Direct Syscalls](#direct-syscalls)
1. [Execution from DLL](#execution-from-dll)

### C Data Types and Structures

* In C, we have some data types & structures which are not in Python:

  * Pointers - variables that store memory addresses, not values
  * Structures (struct) - collections of grouped variables under a single type

```py
from ctypes import *
# module which provides C-compatible data types
# used to directly call functions in DLLs from Python

# in C, data types need to be declared
b0 = c_bool(0)
b1 = c_bool(1)

print(b0)
# c_bool(False)
print(b0.value)
# False
print(b1)
# c_bool(True)
print(b1.value)
# True

# strings
c0 = c_char_p(b"test")
print(c0.value)
# b'test'

# when changing the value of pointer instances
# we are actually changing the memory location the variable is pointing to

print(c0)
# prints memory location
c0 = c_char_p(b"test1")
print(c0)
# different memory location
print(c0.value)
# b'test1'

# we can work with string buffers if address needs to be unchanged
p0 = create_string_buffer(5)
# 5 bytes buffer, initialized with null bytes
print(p0)
# prints memory location
print(p0.raw)
# b'\x00\x00\x00\x00\x00'
print(p0.value)
# b''

p0.value = b"a"
print(p0.raw)
# b'a\x00\x00\x00\x00'
print(p0)
# unchanged memory location

i = c_int(42)
pi = pointer(i)
# create pointer

print(i)
# c_long(42)
print(pi)
# prints address
print(pi.contents)
# c_long(42)

# we can also create a reference to a value
# using the byref() function
# and look at the value pointed to using cast()
pt = byref(p0)
print(pt)
# prints address
print(cast(pt, c_char_p).value)
# b'a'
print(cast(pt, POINTER(c_int)).contents)
# c_long(97)
# view integer representation
```

```py
from ctypes import *

# structures in C
class PERSON(Structure):
  _fields_ = [("name", c_char_p),
              ("age", c_int)]

bob = PERSON(b"bob", 30)
print(bob.name)
# b'bob'
print(bob.age)
# 30

person_array_t = PERSON * 3
# creating list for 3 people
print(person_array_t)

person_array = person_array_t()
# creating the actual array of the defined type

person_array[0] = PERSON(b"bob", 30)
person_array[1] = PERSON(b"alice", 20)
person_array[2] = PERSON(b"mallory", 50)

for person in person_array:
  print(person)
  print(person.name)
  print(person.age)
```

### Interfacing with Windows API

```py
from ctypes import *
from ctypes.wintypes import HWND, LPCSTR, UINT, INT, LPSTR, LPDWORD, DWORD, HANDLE, BOOL

# for a MessageBox hello-world implementation
# refer Microsoft Win32 API docs
# MessageBox in user32.dll
MessageBoxA = windll.user32.MessageBoxA
MessageBoxA.argtypes = (HWND, LPCSTR, LPCSTR, UINT)
MessageBoxA.restype = INT

print(MessageBoxA)
# function pointer

# parameter values
lpText = LPCSTR(b"World")
lpCaption = LPCSTR(b"Hello")
MB_OK = 0x00000000

# calls the MessageBoxA function
MessageBoxA(None, lpText, lpCaption, MB_OK)

# retrieves name of user for current thread
GetUserNameA = windll.advapi32.GetUserNameA
GetUserNameA.argtypes = (LPSTR, LPDWORD)
GetUserNameA.restype = INT

# to store username
buffer_size = DWORD(8)
# create buffer
buffer = create_string_buffer(buffer_size.value)

GetUserNameA(buffer, byref(buffer_size))
print(buffer.value)
# b'sv'

# for debugging, we can use GetLastError to get last error code
error = GetLastError()

if error:
  print(error)
  print(WinError(error))

# using Windows-specific structures
class RECT(Structure):
  _fields_ = [("left", c_long),
              ("top", c_long),
              ("right", c_long),
              ("bottom", c_long)]

# for GetWindowRect function
rect = RECT()

GetWindowRect = windll.user32.GetWindowRect
GetWindowRect.argtypes = (HANDLE, POINTER(RECT))
GetWindowRect.restype = BOOL

# to fetch handle, we can use GetForegroundWindow

hwnd = windll.user32.GetForegroundWindow()
GetWindowRect(hwnd, byref(rect))

print(rect.left)
print(rect.top)
print(rect.right)
print(rect.bottom)
```

### Undocumented API Calls

* Not all Windows APIs are documented on MSDN - most of the documented APIs operate in user mode.

* When calling a user mode API, we eventually end up in kernel mode as Windows API are an abstraction layer over the native API.

* The native API calls are defined in NTDLL; can be used for creating exploits as these are lesser used.

* Implementing ```VirtualAlloc``` using Windows API (MSDN):

```py
from ctypes import *
from ctypes import wintypes

kernel32 = windll.kernel32
# for Windows and C types
SIZE_T = c_size_t

VirtualAlloc = kernel32.VirtualAlloc
VirtualAlloc.argtypes = (wintypes.LPVOID, SIZE_T, wintypes.DWORD, wintypes.DWORD)
VirtualAlloc.restype = wintypes.LPVOID

# values for constants from MSDN
MEM_COMMIT = 0x00001000
MEM_RESERVE = 0x00002000
PAGE_EXECUTE_READWRITE = 0x40

ptr = VirtualAlloc(None, 1024 * 4, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE)
error = GetLastError()

if error:
  print(error)
  print(WinError(error))

# check where memory is allocated
print("VirtualAlloc: ", hex(ptr))

# to keep the Python process alive
# can verify alloc using ProcessHacker
input()
```

* Implementing ```VirtualAlloc``` using native API (NTDLL):

```py
from ctypes import *
from ctypes import wintypes

nt = windll.ntdll
NTSTATUS = wintypes.DWORD

NtAllocateVirtualMemory = nt.NtAllocateVirtualMemory
NtAllocateVirtualMemory.argtypes = (wintypes.HANDLE, POINTER(wintypes.LPVOID), wintypes.ULONG, POINTER(wintypes.ULONG), wintypes.ULONG, wintypes.ULONG)
NtAllocateVirtualMemory.restype = NTSTATUS

# GetCurrentProcess to get pseudo handle for current process
# pseudo handle defined as a constant
handle = 0xffffffffffffffff
base_address = wintypes.LPVOID(0x0)
zero_bits = wintypes.ULONG(0)
size = wintypes.ULONG(1024 * 12)
MEM_COMMIT = 0x00001000
MEM_RESERVE = 0x00002000
PAGE_EXECUTE_READWRITE = 0x40

ptr = NtAllocateVirtualMemory(handle, byref(base_address), zero_bits, byref(size), MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE)

if ptr != 0:
  print("error")
  print(ptr)

print("NtAllocateVirtualMemory: ", hex(base_address.value))

input()
```

### Direct Syscalls

* Every native API call has a specific number that represents it (syscall), these differ between different versions of Windows.

* To make a syscall, we need to move the correct number to a register; in x64, the syscall instruction will then enter kernel mode.

* With direct syscalls in Assembly, we can completely remove any Windows DLL imports:

```py
from ctypes import *
from ctypes import wintypes

SIZE_T = c_size_t
NTSTATUS = wintypes.DWORD

MEM_COMMIT = 0x00001000
MEM_RESERVE = 0x00002000
PAGE_EXECUTE_READWRITE = 0x40

# syscalls referred from online sources like
# Windows system call tables

# for Windows 10, 20H2 version
# syscall number for NtAllocateVirtualMemory is 0x0018

# to check if syscall succeeded or not
def verify(x):
  if not x:
    raise WinError()

# we can use an app like x64dbg to write Assembly code
# it has to be stored as shellcode in Python for it to work

"""
mov r10, rcx
mov eax, 0x18
syscall
ret
"""

# shellcode
buf = create_string_buffer(b"insert shellcode from x64dbg")
buf_addr = addressof(buf)
print(hex(buf_addr))

# we also need to change memory protection to allow execute operation
# for the shellcode to work

VirtualProtect = windll.kernel32.VirtualProtect
VirtualProtect.argtypes = (wintypes.LPVOID, SIZE_T, wintypes.DWORD, wintypes.LPDWORD)
VirtualProtect.restype = wintypes.INT

old_protection = wintypes.DWORD(0)
protect = VirtualProtect(buf_addr, len(buf), PAGE_EXECUTE_READWRITE, byref(old_protection))
verify(protect)

syscall_type = CFUNCTYPE(NTSTATUS, wintypes.HANDLE, POINTER(wintypes.LPVOID), wintypes.ULONG, POINTER(wintypes.ULONG), wintypes.ULONG, wintypes.ULONG)
syscall_function = syscall_type(buf_addr)

# to make the actual syscall

handle = 0xffffffffffffffff
base_address = wintypes.LPVOID(0x0)
zero_bits = wintypes.ULONG(0)
size = wintypes.ULONG(1024 * 12)

ptr = syscall_function(handle, byref(base_address), zero_bits, byref(size), MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE)

if ptr != 0:
  print("error")
  print(ptr)

print("Syscall allocation: ", hex(base_address.value))

input()
```

### Execution from DLL

* DLLs (Dynamic Link Libraries) are similar to executables; these files contain code & data that can be used by multiple programs.

* DLLs cannot be directly executed, but they can be linked or loaded at run time.

* Custom DLL used for this example (can be compiled in Visual Studio):

```c
#include "pch.h"
#include <stdio.h>

extern "C"
{
  __declspec(dllexport) void hello()
  {
    puts("hello from dll");
  }
  __declspec(dllexport) int length(char* input)
  {
    return strlen(input);
  }
  __declspec(dllexport) int add(int a, int b)
  {
    return a + b;
  }
  __declspec(dllexport) void add_p(int* a, int* b, int* result)
  {
    *result = *a + *b;
  }
};
```

* Using an app like ```Dependency Walker```, we can check the dependencies for our custom DLL.

* Execution from DLL:

```py
from ctypes import *

lib = WinDLL("<path to Dll.dll>")
lib.hello()
# prints hello message

# follow good practice of defining functions
lib.length.argtypes = (c_char_p, )
lib.length.restype = c_int
str1 = c_char_p(b"test")
print(lib.length(str1))
# 4

lib.add.argtypes = (c_int, c_int)
lib.add.restype = c_int
print(lib.add(2, 3))
# 5

lib.add_p.argtypes = (POINTER(c_int), POINTER(c_int), POINTER(c_int))
x = c_int(2)
y = c_int(4)
result = c_int(0)

print("Before addition ", result.value)
lib.add_p(byref(x), byref(y), byref(result))
print("After addition ", result.value)
```

<br>

## Extending Python

1. [BeautifulSoup](#beautifulsoup)
2. [Py2exe](#py2exe)
3. [Sockets](#sockets)
4. [Scapy](#scapy)
5. [Subprocess](#subprocess)
6. [Threading](#threading)
7. [Pycryptodome](#pycryptodome)
8. [Argparse](#argparse)

### BeautifulSoup

```py
import requests
from bs4 import BeautifulSoup

page = requests.get("https://247ctf.com/scoreboard")
# get html of page

# analyze html structure of page
# install and use bs4 to parse html

soup = BeautifulSoup(page.content, "html.parser")
print(soup.text)
# print only text, not the html elements

print(soup.title.string)
# print title string of webpage

print(soup.find("a"))
# find first link in page

for link in soup.find_all("a"):
  print(link)
  print(link.get("href"))
  # print the link and the href

print(soup.find(id="fetch-error"))
# fetch elements with particular id

print(soup.find(class_="nav-link"))
# print elements with particular class
# class_ is used as class is keyword in Python

# to get the table from page
table = soup.find("table")
table_body = table.find("tbody")
rows = table_body.find_all("tr")

for row in rows:
  cols = [x.text.strip() for x in row.find_all("td")]
  # multiple columns in each row of table
  # .text.strip() cleans out the contents
  print("{} is in {} place with {}".format(cols[2], cols[0], cols[4]))
```

### Py2exe

```py
'''
py2exe can be used to bundle Python program to an exe
to be run in machine without Python environment

assume we have the program to be bundled
'hello.py' written already
'''

from py2exe import freeze
freeze(
  console = [{'script':'hello.py'}],
  options = {'py2exe': {'bundle_files': 1, 'compressed': True}},
  zipfile = None
)
# creates .exe in destination subfolder specified on running program
```

### Sockets

```py
import socket

ip = socket.gethostbyname('247ctf.com')
print(ip)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# first parameter is for transport protocol, IPv4
# second parameter is for TCP

s.connect(("247ctf.com", 80))
# open socket connection to host on port 80

s.sendall(b"HEAD / HTTP/1.1\r\nHost: 247ctf.com\r\n\r\n")
# send HEAD request
print(s.recv(1024).decode())
# print received data
# 1024 bytes is max amount of data received at once

s.close()
# close socket connection

# for creating & binding socket connections

client = False
server = False
port = 8080
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

if server:
  s.bind(("127.0.0.1", port))
  s.listen()
  while True:
    connect, addr = s.accept()
    connect.send(b"Connected to socket")
    # send data to socket connection
    connect.close()

if client:
  s.connect(("127.0.0.1", port))
  print(s.recv(1024))
  s.close()

'''
check if server is able to send data
using client = False, server = True
then test if client is able to receive data
using client = True, server = False

we can also scan common ports and connect to any open port
'''

for port in [22, 80, 139, 443, 445, 8080]:
  s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  socket.setdefaulttimeout(1)
  # wait for only 1 second
  result = s.connect_ex(("127.0.0.1", port))
  # similar to connect, but it raises an error instead of exception
  if result == 0:
    print("Port {} is open".format(port))
  else:
    print("Port {} is closed".format(port))
  s.close()

```

### Scapy

```py
from scapy.all import *

'''
library for packet manipulation
we can craft packets at different layers as well
'''

ip_layer = IP(dst="247ctf.com")
icmp_layer = ICMP()
packet = ip_layer / icmp_layer
# used to stack layers

r = send(packet)
print(packet.show())
# print crafted packet details

# to review the exact packet on Wireshark
# wireshark(packet)

# send and receive packets to broadcast destination
# using ARP target address
ans, unans = srp(Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst="192.168.10.0/24"), timeout=3, verbose=False)
# to print hosts which answered to sent packets
for i in ans:
  # print(i) gives verbose data
  print(i[1].psrc)
  # prints only IP


# port scanner
# by identifying 3 way handshake
SYN = 0x02
RST = 0x04
ACK = 0x10

for port in [22, 80, 139, 443, 445, 8080]:
  # sending SYN to destination
  # source port randomly generated
  tcp_connect = sr1(IP(dst="127.0.0.1")/TCP(sport=RandShort(), dport=port, flags="S"), timeout=1, verbose=False)

  # successful handshake
  if tcp_connect and tcp_connect.haslayer(TCP):
    response_flags = tcp_connect.getlayer(TCP).flags
    if response_flags == (SYN + ACK):
      snd_rst = send(IP(dst="127.0.0.1")/TCP(sport=RandShort(), dport=port, flags="AR"), verbose=False)
      print("Port {} is open".format(port))
    elif response_flags == (RST + ACK):
      print("Port {} is closed".format(port))
  else:
    print("Port {} is closed".format(port))


# packet sniffing
from scapy.layers.http import HTTPRequest

def process(packet):
  if packet.haslayer(HTTPRequest):
    print(packet[HTTPRequest].Host.decode() + packet[HTTPRequest].Path.decode())

# use inbuilt sniff function for packet sniffing based on callback
sniff(filter="port 80", prn=process, store=False)


# analyze pcap file
scapy_cap = rdpcap("test.pcap")
for packet in scapy_cap:
  if packet.getlayer(ICMP):
    print(packet.load)
    # extract data from ICMP packets
```

### Subprocess

```py
import subprocess

# pass commands to be run as list
# use shell=True for invoking a shell
subprocess.call(["calc"])

# check_call checks for errors
out = subprocess.check_call(["cmd", "/c" "asd"])

out = subprocess.check_output(["cmd", "/c", "whoami"])
print("Output: {}".format(out.decode()))
```

### Threading

```py
import threading, time
from datetime import datetime

def sleeper(i):
  print("hello from %d!" % i)
  time.sleep(i)
  print("goodbye from %d!" % i)

print(datetime.now().strftime("%H:%M:%S"))

"""
if we call sleeper() multiple times
we have to wait until it is completed

by using threading, we can run it
on parallel threads
for concurrent execution
"""

threading.Thread(target=sleeper, args=(0,)).start()
threading.Thread(target=sleeper, args=(2,)).start()
threading.Thread(target=sleeper, args=(4,)).start()

# we can add a delay to it
threading.Timer(1, sleeper, [1]).start()

print(datetime.now().strftime("%H:%M:%S"))

"""
print output and get input
at the same time
"""

stop = False

def input_thread():
  global stop
  while True:
    user_input = input("Should we stop?: ")
    print("User says: {}".format(user_input))
    if user_input == "yes":
      stop = True
      break

def output_thread():
  global stop
  count = 0
  while not stop:
    print(count)
    count += 1
    time.sleep(1)

t1 = threading.Thread(target=input_thread).start()
t2 = threading.Thread(target=output_thread).start()
```

```py
import threading, time

"""
thread locking demo
pop elements from list
using synced threads
so that no two threads pop the same element
this follows a sequential order
"""

data_lock = threading.Lock()
data = [x for x in range(1000)]

def sync_consume_thread():
  global data_lock, data
  while True:
    data_lock.acquire()
    if len(data) > 0:
      print(threading.current_thread().name, data.pop())
    data_lock.release()

threading.Thread(target=sync_consume_thread).start()
threading.Thread(target=sync_consume_thread).start()
threading.Thread(target=sync_consume_thread).start()
```

### Pycryptodome

```py
# install pycryptodome using pip
from Crypto.Random import get_random_bytes

# generate random 256-bit key
key = get_random_bytes(32)
print(key)

from Crypto.Protocol.KDF import PBKDF2

salt = get_random_bytes(32)
# we can also use a fixed salt
# so the key will behave as a function of password
password = "password123"
key = PBKDF2(password, salt, dkLen=32)
print(key)

# encryption using AES

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

to_encrypt = b"encrypt this string"
cipher = AES.new(key, AES.MODE_CBC)
print(cipher.iv)
ciphered_data = cipher.encrypt(pad(to_encrypt, AES.block_size))
print(ciphered_data)

# cipher object is stateful
# we cannot use same object for both encryption and decryption

cipher = AES.new(key, AES.MODE_CBC, iv=cipher.iv)
plaintext_data = unpad(cipher.decrypt(ciphered_data), AES.block_size)
print(plaintext_data)

# using stream ciphers

from Crypto.Cipher import ARC4
cipher = ARC4.new(key)
encrypted = cipher.encrypt(to_encrypt)
print(encrypted)

cipher = ARC4.new(key)
plaintext = cipher.decrypt(encrypted)
print(plaintext)

# using asymmetric encryption

from Crypto.PublicKey import RSA

# generate 1024-bit RSA key
key = RSA.generate(1024)
encrypted_key = key.exportKey(passphrase=password)
print(encrypted_key)

pub = key.publickey()
print(pub.exportKey())

# inbuilt functions
print(key.can_encrypt())
print(key.can_sign())
print(key.has_private())
print(pub.has_private())

from Crypto.Cipher import PKCS1_OAEP

cipher = PKCS1_OAEP.new(pub)
encrypted = cipher.encrypt(to_encrypt)
print(encrypted)

cipher = PKCS1_OAEP.new(key)
plaintext = cipher.decrypt(encrypted)
print(plaintext)

# verifying digital signatures

from Crypto.Hash import SHA512

plain_hash = SHA512.new(to_encrypt).digest()
hashed = int.from_bytes(plain_hash, byteorder='big')
print(hashed)

signature = pow(hashed, key.d, key.n)
print(signature)

signature_hash = pow(signature, key.e, key.n)
print(signature_hash)

print(hashed == signature_hash)
# if True, the signature is valid
```

### Argparse

```py
import argparse

parser = argparse.ArgumentParser(description="Example Python CLI")

# positional args
parser.add_argument("name", help="Enter name", type=str)
parser.add_argument("power", help="Enter power",type=int)

# optional args
parser.add_argument("-bh", "--blackhat", default=False, action="store_true")
parser.add_argument("-wh", "--whitehat", default=True, action="store_false")
# can add required=True if parameter required

# arg type
parser.add_argument("-ht", "--hackertype", choices=["whitehat", "blackhat", "greyhat"])

args = parser.parse_args()
print(args)

if args.blackhat:
  hacker_type = "blackhat"
elif args.whitehat:
  hacker_type = "whitehat"
else:
  hacker_type = "unknown"

print("{} is a {} hacker".format(args.hacker_name, hacker_type))
```















































































