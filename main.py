rgb_colors=[ (249, 229, 236),  (99, 141, 60), (49, 92, 143), (145, 81, 44), (170, 14, 28), (160, 56, 87), (227, 154, 8), (209, 162, 105), (235, 217, 75), (66, 30, 43), (236, 240, 246), (37, 142, 47), (222, 225, 4), (48, 136, 80), (146, 47, 96), (95, 193, 168), (120, 161, 172), (19, 54, 47)]
from turtle import Turtle,Screen,colormode
import random
colormode(255)
tim=Turtle()
tim.penup()
tim.goto(-200,-200)

tim.pendown()
for i in range(10):
    for j in range(10):
        tim.dot(20,random.choice(rgb_colors))
        tim.penup()
        tim.forward(50)
    position=tim.pos()
    tim.goto(-200,position[1]+50)
    tim.pendown()




screen = Screen()
screen.exitonclick()