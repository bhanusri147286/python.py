

1. Integer (int)
a = 10
b = 20

sum = a + b

print("A =", a)
print("B =", b)
print("Sum =", sum)


Output:

A = 10
B = 20
Sum = 30

2. Float (float)
price = 99.50
quantity = 3

total = price * quantity

print("Price:", price)
print("Quantity:", quantity)
print("Total:", total)

3. String (str)
name = "Rahul"

print("Name:", name)
print("Length:", len(name))
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())

4. Boolean (bool)
age = 20

is_adult = age >= 18

print("Age:", age)
print("Is adult:", is_adult)


Output:

Age: 20
Is adult: True

5. List

A list can contain multiple values and can be changed.

fruits = ["apple", "banana", "mango"]

print(fruits)
print("First fruit:", fruits[0])

fruits.append("orange")

print("After adding:", fruits)

6. Tuple

A tuple is similar to a list, but normally cannot be changed after creation.

colors = ("red", "green", "blue")

print("Colors:", colors)
print("First color:", colors[0])
print("Number of colors:", len(colors))

7. Set

A set stores unique values.

numbers = {10, 20, 30, 20, 10}

print(numbers)

numbers.add(40)

print("After adding:", numbers)


Notice that duplicate 10 and 20 values are removed.

8. Dictionary

A dictionary stores data as key-value pairs.

student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

print("Name:", student["name"])
print("Age:", student["age"])
print("Course:", student["course"])

9. Input from user
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("Hello", name)
print("Your age is", age)

10. If-else
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

11. For loop
for i in range(1, 6):
    print(i)


Output:

1
2
3
4
5

12. While loop
i = 1

while i <= 5:
    print(i)
    i = i + 1

13. Function
def add(a, b):
    return a + b

result = add(10, 20)

print("Result:", result)

14. Even or odd
number = int(input("Enter a number: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")

15. Largest of three numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

16. Factorial
number = int(input("Enter a number: "))

factorial = 1

for i in range(1, number + 1):
    factorial = factorial * i

print("Factorial:", factorial)

17. Prime number
number = int(input("Enter a number: "))

if number < 2:
    print("Not a prime number")
else:
    prime = True

    for i in range(2, number):
        if number % i == 0:
            prime = False
            break

    if prime:
        print("Prime number")
    else:
        print("Not a prime number")

18. Reverse a string
text = input("Enter a string: ")

reverse = text[::-1]

print("Reverse:", reverse)

19. Count vowels
text = input("Enter a string: ")

count = 0

for character in text:
    if character in "aeiouAEIOU":
        count += 1

print("Number of vowels:", count)

20. Simple calculator
a = float(input("Enter first number: "))
operator = input("Enter operator (+, -, *, /): ")
b = float(input("Enter second number: "))

if operator == "+":
    print("Result:", a + b)
elif operator == "-":
    print("Result:", a - b)
elif operator == "*":
    print("Result:", a * b)
elif operator == "/":
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")

Main Python types to learn
Type	Example
int	10
float	10.5
str	"Hello"
bool	True
list	[1, 2, 3]
tuple	(1, 2, 3)
set	{1, 2, 3}
dict	{"name": "Rahul"}
NoneType	None

