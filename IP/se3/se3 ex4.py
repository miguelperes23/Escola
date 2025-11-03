import turtle 
s = turtle.getscreen()
t = turtle.Turtle()


v1 = int(input("Valor 1: "))
v2 = int(input("Valor 2: "))
v3 = int(input("Valor 3: "))

for x in range(2):
    
    t.forward(40)
    
    t.left(90)
     
    t.forward(v1)
    
    t.left(90)
    
    
    

t.penup()
t.forward(60)
t.pendown()

for x in range(2):
    
    t.forward(40)
    
    t.left(90)
     
    t.forward(v2)
    
    t.left(90)

t.penup()
t.forward(60)
t.pendown()

for x in range(2):
        
        t.forward(40)
        
        t.left(90)
         
        t.forward(v3)
        
        t.left(90)

turtle.done()