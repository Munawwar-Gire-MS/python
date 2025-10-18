#This program is about adding two number using functions :
'''
We will initate a function called addtion and in this fucntion we wil pass two arguments x and y.
We will call the function and pass the values in the argument.
To make it more interactive lets pass the values using user input.
'''
def addtion(x,y):
    addition=x+y
    print("The addition of two numbers",x,"and",y,"is",addition,end=" ")

m=int(input("Please enter the first number : "))
n=int(input("Please enter the second number : "))

addtion(m,n)