
speed=float(input("What is the speed in km/h?"))
distance = 42.195
def calculate(speed):
thetime = distance/speed
hours = int(thetime)
minutes = int((thetime - hours)*60)
print("At ",(speed), " km/h ;it will take approximately,",(hours), "hours and", (minutes),"minutes
to finish a marathon ⋆｡◛ ⊹
₊⋆")
print((calculate)(speed))