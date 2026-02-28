from time import *   # we use heare time module
import random as r   




def mistake(partest, usertest):
    error = 0 
    for i in range(len(partest)):
        try:
            if partest[i] != usertest[i]:
                error = error+1
        except : 
            error = error +1

    return error

def speed_time(time_start, time_end, userinput):
    time_dealy = time_end - time_start
    time_R = round(time_dealy,2)
    speed = len(userinput) / time_R
    return round(speed)


test = "A Paragraph iss a self- contained unit of dicoure in  Paragraph iss a self- contained unit of dicoure in ",
"my name is gorav", " welcome  to wscube tech jodhpur", 
test1 = r.choice(test)
print("****** typing speed calculator ******")
print(test1)
print()   #ye ek line ka break de dega 
print()
time_1 = time()
testinput= input("Enter : ")
time_2 = time()

print('Speed :',speed_time(time_1,time_2,testinput)," w/ sec")
print("Error : ", mistake(test1, testinput))