
unit = [""] * (3)

unit[0] = "Fahrenheit"
unit[1] = "Celsius"
unit[2] = "Kelvin"
measurement = "Kelvin"
print("Choose the unit of measurement that you want uwu: between Fahrenheit, Celsius or Kelvin")
unit[2] = input()
if unit[2] == measurement:
    print("Enter TEMPERATURE UWU")
    t = float(input())
    c = t - 273.15
    print("Kelvin to Celsius: " and c)
    if 0 > c:
        print("Too cold like him")
    else:
        if 35 > c:
            print("Safe temperature! :)")
        else:
            print("ITS TO  HOT BY SEVENTEEN ")
else:
    if unit[1] == unit[2]:
        print("Enter TEMPERATURE PLSSSSS")
        t = float(input())
        c = t - 32 * 5 / 9
        print("Fahrenheit to Celsius: " and c)
        if 0 > c:
            print("Too cold pareha niya")
        else:
            if 35 > c:
                print("Safe temperature")
            else:
                print("ITS TOO HOT BY SEVENTEEN ")
    else:
        if unit[2] == unit[0]:
            print("Enter the temperature please GOOD BOI")
            t = float(input())
            c = t
            if 0 > c:
                print("Too cold! :(")
            else:
                if 35 > c:
                    print("Safe temperature")
                else:
                    print("ITS TO  HOT BY SEVENTEEN ")
        else:
            print("IT IS INVALID SORRY! >:(")
