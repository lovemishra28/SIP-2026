# PATIENT HEALTH SCREENING SYSTEM

# 1. Unit Conversion Functions

def cm_to_m(cm):
    return cm / 100

def lb_to_kg(lb):
    return lb * 0.453592

def c_to_f(c):
    return (c * 9/5) + 32


# 2. Safe BMI Calculator

def calculate_bmi(weight, height):
    try:
        weight = float(weight)
        height = float(height)

        if height == 0:
            raise ValueError("Height cannot be zero")

        if weight <= 0 or height < 0:
            raise ValueError("Weight and height must be positive")

        bmi = weight / (height ** 2)
        return bmi

    except (ValueError, TypeError) as e:
        print("BMI Error:", e)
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


# 4. Patient Records (List of Dictionaries)

patients = [

    {
        "name": "Aman",
        "age": 25,
        "weight": 70,
        "weight_unit": "kg",
        "height_cm": 175,
        "temperature_c": 37
    },

    {
        "name": "Riya",
        "age": 35,
        "weight": 150,
        "weight_unit": "lb",
        "height_cm": 160,
        "temperature_c": 38
    },

    {
        "name": "Rahul",
        "age": 65,
        "weight": 80,
        "weight_unit": "kg",
        "height_cm": 170,
        "temperature_c": 38
    },

    {
        "name": "Neha",
        "age": 62,
        "weight": 60,
        "weight_unit": "kg",
        "height_cm": 0,
        "temperature_c": 37
    }

]


# 5. Batch Processing

print("==========================================")
print("       PATIENT HEALTH SCREENING REPORT")
print("==========================================")

for patient in patients:

    # Convert weight into kg
    if patient["weight_unit"] == "lb":
        weight_kg = lb_to_kg(patient["weight"])
    else:
        weight_kg = patient["weight"]

    # Convert height into meters
    height_m = cm_to_m(patient["height_cm"])

    # Convert temperature into Fahrenheit
    temp_f = c_to_f(patient["temperature_c"])

    # Calculate BMI
    bmi = calculate_bmi(weight_kg, height_m)

    # Classify BMI
    bmi_status = classify_bmi(bmi)

    # Fever status
    if temp_f > 99.5:
        temp_status = "Fever"
    else:
        temp_status = "Normal"

    # High priority identification
    if temp_f > 99.5 and patient["age"] > 60:
        priority = "HIGH PRIORITY"
    else:
        priority = "Normal Priority"

    # Display Report
    print("\n------------------------------------------")
    print("Patient Name:", patient["name"])
    print("Age:", patient["age"])
    print("Weight in KG:", round(weight_kg, 2))
    print("Height in Meters:", round(height_m, 2))
    print("Temperature in F:", round(temp_f, 2))

    if bmi is not None:
        print("BMI:", round(bmi, 2))
    else:
        print("BMI: Cannot be calculated")

    print("BMI Classification:", bmi_status)
    print("Temperature Status:", temp_status)
    print("Priority Status:", priority)

print("\n==========================================")
print("       SCREENING COMPLETED")
print("==========================================")