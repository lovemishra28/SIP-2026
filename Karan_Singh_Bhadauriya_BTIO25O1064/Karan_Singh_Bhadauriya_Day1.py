def details():
    name = input("Please enter your name:")
    age = int(input("Please enter you age (years):"))
    weight = int(input("Please enter you weight (lbs):"))
    height = int(input("Please enter you height (cm):"))
    temp = int(input("Enter your Body Temperature ( C ):"))

def conversions():
  kg = weight/2.205
  metres = height/100
  faht = ((9*temp)/5) + 32

def BMI():
  bmi = kg/(metres**2)

  if(bmi<18.5):
    print("You are Underweight, Please eat properly!")
  elif(18.5<bmi<25):
    print("You are Healthy!")
  elif(25<bmi<30):
    print("You are over-weight, please cut some calories!")
  else:
    print("You are obese and your heart is in danger!")
