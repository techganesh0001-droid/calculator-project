while True :
      num1= int( input("Enter first number:"))
      num2 = int( input("Enter second number:"))
      op= input("Enter operator (+ , - , * , / ) or exit :")

      if op.lower( ) == "exit" : 
          print(" Goodbye")
          break
          
      if op == "+" :
          print("Result =" , num1 + num2 ) 
          
      elif op == "-" : 
          print( " Result =" , num1 - num2 )
       
      elif op == "*" :
          print("Result =" , num1 * num2 )
          
      elif op == "/" : 
          if num2 == 0 :
                   print("Cannot divided by zero")
          else : 
                   print("Result =" ,  num1 / num2)
       
      else :
          print("Invalid operator")
          