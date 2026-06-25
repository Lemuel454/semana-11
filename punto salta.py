import turtle 
import time

pantalla = turtle.Screen()
pantalla.title("punto rojo saltando")
pantalla.bgcolor("white")
pantalla.setup(width=600, height = 400)

punto = turtle.Turtle()
punto.shape("circle")
punto.color("red")
punto.penup()
punto.goto(0, -100)

while True:
    for i in range(50):
        punto.sety(punto.ycor() + 2)
        time.sleep(0.01)
    
    for i in range(50):
        punto.sety(punto.ycor() - 2)
        time.sleep(0.01)

