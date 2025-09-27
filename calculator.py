import math 
import sys
a = float(input("Введите число а :\n" ))
b = float(input("Введите число b :\n"))
c1 = a + b
c2 = a - b
c3 = a * b 
c4 = a / b
c5 = a ** b
c6 = a ** 0.5
c7 = a ** float(1/3)
c8 = b ** 0.5
c9 = b ** float(1/3)
c10 = b ** a
с11 = (a / b) * 100
c12 = math.log(a, b)
c13 = math.factorial(int(a))
c14 = math.factorial(int(b))

oper = input ("Выберите операцию(+, -, *, /, !, %, a ** b(or b ** a), sqrt(square root) a(or b), cbrt(cube root) a(or b))\n")
if oper == "+" : 
     print("Сумма : ", c1)
elif oper == "-" :
    print("Разность : ", c2)
elif oper == "*" : 
     print("Умножение : ", c3)
elif oper == "/" :     
     print("Деление a на b : ", c4)
elif oper == "a ** b"  : 
     print("a в степени b : ", c5)
elif oper == "b ** a" :     
     print("b в степени a : ", c10)
elif oper == "sqrt a" :     
     print("a под корнем : ", c6)
elif oper == "cbrt a" :     
     print("a под кубическим корнем : ", c7)
elif oper == "sqrt b" :     
     print("b под корнем : ", c8)
elif oper == "cbrt b" :     
     print("b под кубическим корнем : ", c9)
elif oper == "%" :     
     print("Процент а от b : ", с11)
elif oper == "log" :     
     print("Логарифм числа", a, "по основанию", b, "равен", c12)
elif oper == "a!" :     
     print("Факториал a :", c13)
elif oper == "b!" :   
    print("Факториал b :", c14)
else  :
      print("Неизвестная операция")

progam_is_running = True

while(progam_is_running):

    answer = input('Желаете продолжить?\n'

      ' Введите + если да и прочий символ, если нет: ')

    if answer != '+':

        progam_is_running = False
    else:
         
     
     oper = input ("Выберите операцию(+, -, *, /, a!(or b!), %, a ** b(or b ** a), sqrt(square root) a(or b), cbrt(cube root) a(or b))\n")
     if oper == "+" : 
        print("Сумма : ", c1)
     elif oper == "-" :
         print("Разность : ", c2)
     elif oper == "*" : 
         print("Умножение : ", c3)
     elif oper == "/" :     
          print("Деление a на b : ", c4)
     elif oper == "a ** b"  : 
          print("a в степени b : ", c5)
     elif oper == "b ** a" :     
          print("b в степени a : ", c10)
     elif oper == "sqrt a" :     
        print("a под корнем : ", c6)
     elif oper == "cbrt a" :     
         print("a под кубическим корнем : ", c7)
     elif oper == "sqrt b" :     
          print("b под корнем : ", c8)
     elif oper == "cbrt b" :     
          print("b под кубическим корнем : ", c9)
     elif oper == "%" :     
         print("Процент а от b : ", с11)
     elif oper == "log" :     
          print("Логарифм числа", a, "по основанию", b, "равен", c12)
     elif oper == "a!" :     
          print("Факториал a :", c13)
     elif oper == "b!" :   
          print("Факториал b :", c14)
     else  :
         print("Неизвестная операция")
