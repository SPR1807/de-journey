
print("hello world")

#Input function
input("What is your name? ")
print("Hello, Pramod")

#Adding a variable to store the name

name = input("What is your name? ")
print("hello" , name)

#Using the end parameter to avoid new line
name=input("What is your name? ")
print("hello, ", end="")
print (name)
#
name = input("What is your name? ")
print ("hello, ", name, sep="???")

print("'hello \nworld'")

#f-strings

name = input("What is your name? ")
print(f"hello, {name}")

# strip() method to remove leading and trailing whitespace from the input
name = input("What is your name? ")
name=name.strip()
print(f"hello, {name}")

"# capitalize() method to capitalize the first letter of the input

name = input("What is your name? ")
name=name.strip()
name=name.capitalize()
print(f"hello, {name}")

#title() method to capitalize the first letter of each word in the input

name = input("What is your name? ")
name=name.strip()
name=name.capitalize()
name=name.title()
print(f"hello, {name}")


# Combining multiple string methods
name = input("What is your name? ")
name = name.strip().title()
print(f"hello, {name}")


# additional example of combining multiple string methods
name = input("What is your name? ").strip().title()
print(f"hello, {name}")

#splitting the input into first and last name using split() method

name = input("What is your name? ").strip().title()
first, last =name.split()
print(f"hello, {first}")


name = input("What is your name? ").strip().title()
first, last = name.split()
print(f"hello, {last}")

#defining a function to greet the user

def hello():
 print("hello")

name = input("what is your name? ")
hello()
print(name)

#def hello(to): using a parameter to greet the user

def hello(to):
    print("hello," , to)

name = input("what is your name? ")
hello(name)

#final version of the function to greet the user using f-strings

def hello(to):
    print(f"hello {to}")
name = input("what is your name? ")
hello(name)


