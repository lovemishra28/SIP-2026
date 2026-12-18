patients=[]

def cm_to_m(cm):
    return cm/100

def lb_to_kg(lb):
    return lb*0.453592

def c_to_f(c):
    return (c*9/5)+32

def calculate_bmi(weight,height):
    try:
        return weight/(height**2)
    except ZeroDivisionError:
        return None

for i in range(3):
    name=input("Name: ")
    age=int(input("Age: "))
    weight=float(input("Weight: "))
    unit=input("Unit(kg/lb): ")
    height=float(input("Height(cm): "))
    temp=float(input("Temperature(C): "))

    if unit.lower()=="lb":
        weight=lb_to_kg(weight)

    height=cm_to_m(height)
    temp_f=c_to_f(temp)
    bmi=calculate_bmi(weight,height)

    if bmi is None:
        status="Invalid Height"
    elif bmi<18.5:
        status="Underweight"
    elif bmi<25:
        status="Normal"
    elif bmi<30:
        status="Overweight"
    else:
        status="Obese"

    if temp_f>99.5 and age>60:
        priority="HIGH PRIORITY"
    else:
        priority="Normal"

    patients.append({
        "Name":name,
        "Age":age,
        "BMI":bmi,
        "Temp(F)":temp_f,
        "Status":status,
        "Priority":priority
    })

print("\nPATIENT HEALTH REPORT")

for p in patients:
    print("Name:",p["Name"])
    print("Age:",p["Age"])
    if p["BMI"] is not None:
        print("BMI:",round(p["BMI"],1))
    else:
        print("BMI: Invalid")
    print("Temperature(F):",round(p["Temp(F)"],1))
    print("Status:",p["Status"])
    print("Priority:",p["Priority"])
    print()