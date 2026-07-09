print("--BMI Calculator--")
try:
 weight=float(input("Enter your weigth: "))
 heigth_cm=float(input("Enter your heigth in cm: "))

 if weight < 0 or heigth_cm < 0 :
  print("Weigth and Heigth can't be negative.")
 else:
  heigth_m=heigth_cm/100

  bmi=weight/(heigth_m**2)
  bmi=round(bmi,2)

  print("Your BMI is: ",bmi)

  if bmi<18.4:
   print("Category:underweigth")
  elif 18.4 <= bmi <24.9:
   print("Category: Normal (Healthy) Weight")
  elif 24.9 <= bmi < 30:
   print("Category: Overweight")
  else:
   print("Category: Obese")
  
except ValueError:
 print("Error:Please enter valid numerical values.")

except ZeroDivisionError:
 print("Division by Zero is not possible")