def fehrnheit_to_celcius(temp):
       c=(temp-32)/1.8
       
       print("in celcius its :")
       return c
def celcius_to_fehrnhit(temp):
    
    f=(temp*1.8)+32
    print("in ferhrnheit its :")
    return f



while True :
    try:
      operation=input("choose operation fehrnheir to celcius choose a or celcius to fehrnheit choose b say quit to quit")
      if operation=="a":
        temp=float(input("give temperature in fehrnheit"))
        print(fehrnheit_to_celcius(temp))
      elif operation =="b":
          temp=float(input("give temperature in celcius"))
          print(celcius_to_fehrnhit(temp))
      elif operation =="quit"  :
            break
      else:  
             print("choose a or b")

    except ValueError:
       print("choose carefully")