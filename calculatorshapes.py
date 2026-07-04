area = 0
side = 0
lenght = 0
width = 0
height = 0
base = 0
radius = 0



square = 0
rectangule = 0
triangle = 0
circle = 0


print ("1) Triangle")
print ("2) Rectangle")
print ("3) Square")
print ("4) Circle")
print ("5) Quit")

shape = int(input("Which shape: "))
if shape == 1:
    bs = int(input("Base: "))
    hg = int(input("Height: "))
    area = (bs * hg) / 2
    print("Area of the triangle is:", area)
elif shape == 2:
    le = int(input("Length: "))
    wi = int(input("Width: "))
    area = le * wi
    print("Area of the rectangle is:", area)
elif shape == 3:
    si = int(input("Side: "))
    area = si ** 2
    print("Area of the square is:", area)
elif shape == 4:
    ra = int(input("Radius: "))
    area = 3.14 * (ra ** 2)
    print("Area of the circle is:", area)
elif shape == 5:
    print("Exiting the program.")
else:
    print ("Wront input")
