def password_checker(password):
    
    if len(password)>=8:
      if password.upper() and password.lower() and password.isdigit():
        print("Password is strong")
      elif password.upper() and password.lower():
        print("Password is medium use digits to make it strong")
      elif password.upper() and password.isdigit():
        print("Password is medium" \
        "use lowercase letters to make it strong")  
      elif password.lower() and password.isdigit():
        print("Password is medium use uppercase letters to make it strong")  
      else:
        print("Password is weak")
    else :
       print("Password is weak enter 8 or more characters")      
while True:
  password = input("Enter your password: ")
  password_checker(password)
  if user_input := input("Do you want to check another password? (yes/no): ").lower() != 'yes':
    break