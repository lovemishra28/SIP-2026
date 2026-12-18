def calculate_bmi(weight, height):
    try:
        bmi = weight / (height * height)
        return bmi
    except:
        print("Invalid height or input")

print(calculate_bmi(70, 1.75))
print(calculate_bmi(70, 0))
