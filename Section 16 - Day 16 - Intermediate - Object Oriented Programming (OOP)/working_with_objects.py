from turtle import Turtle, Screen
from prettytable import PrettyTable

user_table = PrettyTable()
user_table.field_names = ["Name", "Age", "City"]
user_table.add_row(["Alice", 30, "New York"])   
user_table.add_row(["Bob", 25, "Los Angeles"])
user_table.add_row(["Charlie", 35, "Chicago"])
user_table.align = "l"
print(user_table)


timmy = Turtle()
timmy.shape("turtle")
timmy.color("coral")
timmy.forward(100)

screen = Screen()
screen.exitonclick()
print(screen.canvwidth)
