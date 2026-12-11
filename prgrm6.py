import math
def cylinder(radius,height):
     surface_area = 2*math.pi*radius*(radius+height)
     volume = math.pi*radius*radius*height
     print("surface area =",surface_area)
     print("Volume =",volume)
r = int(input("enter the radius:"))
h = int(input("enter the height:"))
cylinder(r,h)