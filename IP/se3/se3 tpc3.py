import turtle 
s = turtle.getscreen()
t = turtle.Turtle()

v = int(input("Comprimento do laddo: "))

r = v/2

t.circle(r)
t.penup()
t.forward(r)
t.pendown()

for x in range(4):
        
        t.left(90)
         
        t.forward(v)
        
turtle.done()