# Simple calculator
# Author: Alina Bondarava
# Language: Python
def add(x, y):
    return x + y
def sub(x, y):
    return x - y
def mul(x, y):
    return  x * y
def div(x, y):
    return x / y
    
name = input('Write your name:' )
print('Hello', name)

num_1 = float(input('Enter first number: '))

print('Select Operation')
print('1. Addition')
print('2. Subtraction')
print('3. Multiplication')
print('4. Division')

choice = input("Enter Choice (1/2/3/4/5): ")

num_2 = float(input("Enter second number: "))
 
if choice == '1':
    print('Answer', add(num_1, num_2))
    
elif choice == '2':
    print('Answer', sub(num_1, num_2))
 
elif choice == '3':
    print('Answer', mul(num_1, num_2))
 
elif choice == '4':
    print('Answer: ', int(div(num_1, num_2)))
