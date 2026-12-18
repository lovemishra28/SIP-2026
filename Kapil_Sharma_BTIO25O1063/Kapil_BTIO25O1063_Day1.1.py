patients = [
    {"name": "Raj", "age": 25, "weight": 70, "height": 175, "temp": 37},
    {"name": "Aman", "age": 65, "weight": 80, "height": 170, "temp": 39},
    {"name": "Riya", "age": 30, "weight": 55, "height": 160, "temp": 36}
]

for p in patients:
    try:
        h = p["height"] / 100
        bmi = p["weight"] / (h * h)
        temp = p["temp"] * 9/5 + 32

        if bmi < 18.5:
            status = "Underweight"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Overweight"
        else:
            status = "Obese"

        if temp > 99.5 and p["age"] > 60:
            priority = "High Priority"
        else:
            priority = "Normal"

        print(p["name"], round(bmi, 2), status, priority)

    except:
        print(p["name"], "Invalid Height")
