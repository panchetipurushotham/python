Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> # taking three numbers as input
>>> a = int (input("enter the first number :"))
enter the first number :5
>>> b = int (input("enter the second number :"))
enter the second number :6
>>> c = int (input("enter the third number :"))
enter the third number :7
>>> 
>>> # performing logical operations
>>> print("\nlogical operations results :")

logical operations results :
>>> print((a>b) and (b>c))
False
>>> print((a>b) or (b>c))
False
>>> print(not(a>b))
True
>>> print(not(b>c))
True
