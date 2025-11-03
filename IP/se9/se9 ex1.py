cara = ["r", "t", "3", "9", "u", "5", "c", "h", "m", "2"]
x=0
for i in cara:
    if i.isdigit():
        x=x+1
cara.reverse(sorted())
print(cara)
print(x)
