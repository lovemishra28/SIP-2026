# PATIENT HEALTH SCREENING SYSTEM

# 1. Unit Conversion Functions

def cm_to_m(height):
    return height / 100

def lb_to_kg(weight):
    return weight * 0.453592

def c_to_f(temp):
    return (temp * 9/5) + 32


# 2. BMI Calculator

def calculate_bmi(weight, height):
    try:
        if height == 0:
            raise ZeroDivisionError

        bmi = weight / (height ** 2)
        return round(bmi, 2)

    except ZeroDivisionError:
        print("Error: Height cannot be zero!")
        return None

    except:
        print("Invalid input!")
        return None


# 3. BMI Classification

def classify_bmi(bmi):
    if bmi is None:
        return "Not Calculated"
    elif bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# 4. Patient Data (List of Dictionaries)

patients = [
    {
        "name": "Rahul",
        "age": 25,
        "weight": 70,
        "unit": "kg",
        "height": 175,
        "temp": 37
    },

    {
        "name": "Priya",
        "age": 65,
        "weight": 150,
        "unit": "lb",
        "height": 160,
        "temp": 39
    },

    {
        "name": "Aman",
        "age": 30,
        "weight": 80,
        "unit": "kg",
        "height": 0,
        "temp": 36
    },

    {
        "name": "Neha",
        "age": 45,
        "weight": 55,
        "unit": "kg",
        "height": 165,
        "temp": 37
    }
]


# 5. Batch Processing

for p in patients:

    print("\n-----------------------------")
    print("PATIENT HEALTH REPORT")
    print("-----------------------------")

    # Weight conversion
    if p["unit"] == "lb":
        weight = lb_to_kg(p["weight"])
    else:
        weight = p["weight"]

    # Height conversion
    height = cm_to_m(p["height"])

    # Temperature conversion
    temp = c_to_f(p["temp"])

    # Calculate BMI
    bmi = calculate_bmi(weight, height)

    # BMI Classification
    status = classify_bmi(bmi)

    # Fever Check
    if temp > 99.5:
        fever = "Fever"
    else:
        fever = "Normal"

    # High Priority Check
    if temp > 99.5 and p["age"] > 60:
        priority = "HIGH PRIORITY"
    else:
        priority = "Normal Priority"

    # Display Report
    print("Name:", p["name"])
    print("Age:", p["age"])
    print("Weight in kg:", round(weight, 2))
    print("Height in meters:", round(height, 2))
    print("Temperature in Fahrenheit:", round(temp, 2))

    print("BMI:", bmi)
    print("BMI Status:", status)
    print("Temperature Status:", fever)
    print("Priority Status:", priority)

    print("-----------------------------")