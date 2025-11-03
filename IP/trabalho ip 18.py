import pickle
import turtle
import datetime
#import pytz
import time
def inicializaTela():
    width = 1048 # this is the widht of th picture
    height = 524 #this is the height of the picture, 
    factor = width/360 #number of horizontal pixels / number of longitude degrees
    screen = turtle.Screen()
    turtle.bgcolor('black')
    screen.setup(width+10, height+50+250)
    screen.setworldcoordinates(0, 0, width, height+250)
def drawMap():
    width = 1048 # this is the widht of th picture
    height = 524    
    myImage = r'C:\Users\Acer\OneDrive\Desktop\IP\anexos_Fusos\BigEarth.gif'
    screen = turtle.Screen()
    screen.register_shape(myImage)
    t = turtle.Turtle(shape=myImage)
    t.hideturtle()
    t.penup()
    t.goto(round(width/2), round(height/2))
    t.stamp()
    t.hideturtle()     

ficheiro_cidades = r'C:\Users\Acer\OneDrive\Desktop\IP\anexos_Fusos\cities.pkl'
with open(ficheiro_cidades, 'rb') as f:
    dados = pickle.load(f)



opcao = -1
while opcao !=5:
    print(" === MENU ===")
    print("1 - Ver lista de cidades")
    print("2 - Escolher 9 cidades")
    print("3 - Ver a longitude e latitude")
    print("4 - Mostrar o mapa")
    print("5 - Sair")
    opcao = int(input("Opcao: "))
    
    if opcao == 1:
        pass
    if opcao == 2:
        pass
    if opcao == 3:
        pass
    if opcao == 4:
        drawMap()
    