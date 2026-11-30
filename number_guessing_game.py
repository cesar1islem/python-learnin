import random 
b=random.randint(1,100)

while True:
 a= int(input("choose a number between 1 and 100 :"))
 if a <b:
    print("higher")
 elif a >b :
    print ("lower")
 else :
   print ("correct !!")    
   break