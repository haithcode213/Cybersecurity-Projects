print("Hello World")
character_name = "Haitham"
print(character_name)
character_age = 19
print(character_age)
print("This guy is named " + character_name)
print("Haitham\nAttout") #\n makes new line
print("Giraffe\"Academy") #actually prints out quotation marks
print(character_name + " is cool") #concatenation (2 strings added tgth)

letter = "Hey m8"
print(character_name.upper()) #makes it all upper case
print(character_name.lower()) #makes it all lower case
print(len(character_name)) #shows how many letters in a string
print(letter[0]) #accesses characters in the string starting from 0
print(letter.replace("m8", "dude")) #replace function

print(10 % 3) #modulus function gives the remainder
my_num = 5
print(str(my_num) + " my favourite number") #have to add str or dont work
print(pow(4,6)) #(4 to power of 6) pow function

from math import * #this line of code is called a module and gives us access to more code in this case maths
print(sqrt(9)) #square root function

name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello " + name + " You are " + age + " years old" + "!")

#Basic Calculator

num1 = input("Enter your first number: ")
num2 = input("Enter your second number: ")

result = int(num1) + int(num2) #need to use int so dont print out as strings
print(result)

colour = input("Enter your color: ")
adjective = input("Enter your adjective: ")
country = input("Enter your country: ")


print("Roses are " + colour)
print("Violets are " + adjective)
print("I love " + country)

football_team = ["Manchester United", "Real Madrid", "Chelsea"]
#index is               0                1           2
random_numbers = [1, 2, 4, 9, 12]
print(football_team[0:2])
random_numbers.extend(football_team) #.extend function combines two lists together
print(random_numbers)


