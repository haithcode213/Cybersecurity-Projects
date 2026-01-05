#Inheritance defines attributes and functions inside a class and makes another class to inherit its functionalities
from Chef_class import Chef
from Chinese_chef import ChineseChef

myChef = Chef()
myChef.make_special_dish()

myChineseChef = ChineseChef()
myChineseChef.make_special_dish()

