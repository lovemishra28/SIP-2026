def validate_patient_priority(temp, age ):
    if temp > 99.5 and age > 60:
        return "High Priority"
    else:
        return "Appropriate Priority"

temp=int(input("Enter temperature: "))
age=int(input("Enter age: "))
print(validate_patient_priority(temp, age))
