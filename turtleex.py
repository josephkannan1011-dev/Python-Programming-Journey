import turtle
from turtle import Turtle
import random 
tom = Turtle()
turtle.colormode(255)
tom.width(10)
direction = [0,90,180,270]
tom.speed("fastest")
tom.shape("arrow")
for _ in range(300):
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    tom.setheading(random.choice(direction))
    tom.forward(30)
    tom.pencolor((r,g,b))
tom.screen.mainloop()