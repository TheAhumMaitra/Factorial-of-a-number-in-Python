#Factorial of a number in Python using recursion
def factorial(number): #a function with number as it's argument
    if number == 1: # if number is 1 then return 1
        return 1

    return number * factorial(number - 1) #or just return number and multiply every time with (num -1) .....eg : 5 * 4-1 = 3

print(factorial(5)) #print the function and pass 5 as it's argument

# LICENSE : MIT
# Author : Ahum Maitra
