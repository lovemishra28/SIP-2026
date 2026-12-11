# Patient Health Screening System

# 1. Unit Conversion Functions

def cm_to_m(height_cm):
    return height_cm / 100


def lb_to_kg(weight_lb):
    return weight_lb * 0.453592


def c_to_f(temp_c):
    return (temp_c * 9/5) + 32


# 2. Safe BMI Calculator

def calculate_bmi(weight, height):
    try:
        if height == 0:
            raise ValueError("Height cannot be zero.")

        if height < 0 or weight < 0:
            raise ValueError("Invalid weight or height.")

        bmi = weight / (height ** 2)
        return round(bmi, 2)

    except (ValueError, TypeError, ZeroDivisionError) as e:
        print("Error:", e)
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


# 4. Fever and High Priority Identification

def check_status(temp_f, age):
    if temp_f > 99.5 and age > 60:
        return "Fever", "HIGH PRIORITY"

    elif temp_f > 99.5:
        return "Fever", "Normal Priority"

    else:
        return "Normal", "Normal Priority"


# 5. Patient Records Using List of Dictionaries

patients = [
    {
        "id": "P01",
        "age": 25,
        "weight": 70,
        "unit": "kg",
        "height": 175,
        "temperature": 37
    },

    {
        "id": "P02",
        "age": 65,
        "weight": 180,
        "unit": "lb",
        "height": 170,
        "temperature": 38
    },

    {
        "id": "P03",
        "age": 45,
        "weight": 60,
        "unit": "kg",
        "height": 160,
        "temperature": 36.8
    }
]


# TEST SCENARIO 1: Normal BMI

print("\n--- TEST SCENARIO 1: NORMAL BMI ---")

bmi = calculate_bmi(70, 1.75)

print("BMI:", bmi)
print("Classification:", classify_bmi(bmi))


# TEST SCENARIO 2: Exception Handling

print("\n--- TEST SCENARIO 2: EXCEPTION HANDLING ---")

bmi = calculate_bmi(70, 0)

print("BMI:", bmi)
print("Program continues successfully.")


# TEST SCENARIO 3: Batch Processing

print("\n--- TEST SCENARIO 3: BATCH PROCESSING ---")

for patient in patients:
    if patient["unit"] == "lb":
        weight = lb_to_kg(patient["weight"])
    else:
        weight = patient["weight"]

    height = cm_to_m(patient["height"])

    temp_f = c_to_f(patient["temperature"])

    bmi = calculate_bmi(weight, height)

    bmi_status = classify_bmi(bmi)

    temp_status, priority = check_status(
        temp_f, patient["age"]
    )

    print("\nPatient ID:", patient["id"])
    print("Age:", patient["age"])
    print("Weight (kg):", round(weight, 2))
    print("Height (m):", height)
    print("Temperature (F):", round(temp_f, 2))
    print("BMI:", bmi)
    print("BMI Classification:", bmi_status)
    print("Temperature Status:", temp_status)
    print("Priority Status:", priority)

print("\nScreening Completed.")
