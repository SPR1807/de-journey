#Calculator


#addition of two numbers

x = input("Enter a number: ")
y = input("Enter another number: ")
z = int(x) + int(y)
print(z)

# float() function to convert the input to float
x = input("Enter a number: ")
y = input("Enter another number: ")
z = float(x) + float(y)
print(z)

 #int() function to convert the input to int

x = int(input("Enter a number: "))
y = int(input("Enter another number: "))
print(x + y)



# float() function to convert the input to float

x = float(input("Enter a number: "))
y = float(input("Enter another number: "))
print(x + y)



x = float(input("Enter a number: "))
y = float(input("Enter another number: "))

z = round(x + y)
print(z)

x = float(input("Enter a number: "))
y = float(input("Enter another number: "))
z = round(x + y)
print(f'{z:,}')



def hello(to = "world"):
    print(f"hello, {to}")

hello()
name = input("What is your name? ")
hello(name)

#main function to greet the user

def main():
    name = input("What is your name? ")
    hello(name)

def hello(to = "world"):
    print("hello,", to)

main()

 #square function to calculate the square of a number

def main():
    x = int(input("Enter a number: "))
    print ("x squared is", square(x))

def square(x):
    return x * x

main()



def main():
    x = int(input("Enter a number: "))
    print ("x power is", pow(x))

def pow(x):
    return x ** 2

main()
