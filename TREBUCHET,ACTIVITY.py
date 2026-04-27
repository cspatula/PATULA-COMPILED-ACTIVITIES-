import math

deg=float(input("Enter the launch angle (degrees):"))
launch=float(input("ENter the maximum horizontal distance (meters):"))



rad=math.radians(deg)


grav=9.8

v=math.sqrt(launch*grav)/math.sin(2*rad)


print(f"required launch speed: {v: .2f} m/s")
