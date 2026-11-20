print("\n\nOperators and predicence")
def demo3():



    print("10 - 2 - 3 =", 10 - 2 - 3)
print("7 + 4.0 =", 7 + 4.0) 
print("10 * 2 ** 3 =", 10 * 2 ** 3)
print("2 ** 3 ** 2 =", 2 ** 3 ** 2)

    #compound intrest balance * (1 + rate/10.0 ** years)
balance = 1000.0
rate = 5.0
years = 10
future = balance * (1 + rate / 100) ** 10
print("Future Value:", future)
demo3()

#demo 4 - floor division and modulous
print("\n\nFloor Divison and Modulous")


print ("17 / 5 =", 17 / 5)
print ("17 // 5 =", 17 // 5)
print("17 % 5", 17 % 5)
   
screenMinutes = 437
print("437 // 7 =", 437 // 7)
print("437 % 17", 437 % 17)

import math
radius = math.sqrt(50)
print(round(math.pi * radius ** 2, 2))

videoSeconds = 754
minutes = videoSeconds // 60
seconds = videoSeconds % 60
print ("Video length", minutes, "Min", seconds, "sec")

# didget tricks
n = 2026
print ("Last digit:", n % 10)
print ("Without last diget", n // 10)
print("Even? remainder is:", n % 2)

# demo 5- built in functions, the math module, roundoff (11.2)
print("\n\ # demo 5- built in functions, the math module, roundoff (11.2)")
def demo5_functions():
    from math import sqrt, pi

    # Built in functions: no import needed.
    print ("abs(-42) =", abs(-42))    #42
    print ("round(3.14159) =", round(3.14159))
    print ("round(3.14159, 3) =", round(3.14159, 3))
    print ("max(52, 64, 37, 89, 34) =", max(52, 64, 37, 89, 34))

    a = 3
    b = 4
    hypotenuse = sqrt(a ** 2 + b ** 2)
    print("hypotonuse:", hypotenuse)

    print("\n\nFind the area of a circle")
    radius = 2.5
    area = pi * radius ** 2
    print("circle area", round(area, 2)) 

    print("\n\n Roundoff error: binary cannot store 4.35 exatcly")
    price = 4.35
    quanity = 100
    total = price * quanity
    print("total", total)
    print("Rounded:", round(total, 2))
demo5_functions()