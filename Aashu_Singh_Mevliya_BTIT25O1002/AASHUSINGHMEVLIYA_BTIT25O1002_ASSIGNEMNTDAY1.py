# PATIENT HEALTH SCREENING SYSTEM
# Python for Biomedical Engineering - SIP Assignment

# 1. UNIT CONVERSION FUNCTIONS

def cm_to_m(cm):
    return cm / 100


def lb_to_kg(lb):
    return lb * 0.453592


def c_to_f(c):
    return (c * 9 / 5) + 32


# 2. SAFE BMI CALCULATOR

def calculate_bmi(weight_kg, height_m):
    try:
        if height_m == 0:
            raise ZeroDivisionError("Height cannot be zero!")

        if weight_kg <= 0 or height_m < 0:
            raise ValueError("Weight and height must be positive.")

        bmi = weight_kg / (height_m ** 2)
        return bmi

    except ZeroDivisionError as error:
        print("BMI Error:", error)
        return None

    except ValueError as error:
        print("BMI Error:", error)
        return None


# 3. BMI CLASSIFICATION

def classify_bmi(bmi):
    if bmi is None:
        return "Not Available"
    elif bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


# 4. FEVER AND HIGH-PRIORITY CHECK

def check_health_status(temp_f, age):
    if temp_f > 99.5:
        temp_status = "Fever"
    else:
        temp_status = "Normal"

    if temp_f > 99.5 and age > 60:
        priority = "HIGH PRIORITY"
    else:
        priority = "Normal Priority"

    return temp_status, priority


# 5. PROCESS ONE PATIENT

def process_patient(patient):
    # Convert weight to kilograms
    if patient["weight_unit"].lower() == "lb":
        weight_kg = lb_to_kg(patient["weight"])
    else:
        weight_kg = patient["weight"]

    # Convert height from centimeters to meters
    height_m = cm_to_m(patient["height_cm"])

    # Convert temperature from Celsius to Fahrenheit
    temp_f = c_to_f(patient["temperature_c"])

    # Calculate and classify BMI
    bmi = calculate_bmi(weight_kg, height_m)
    bmi_category = classify_bmi(bmi)

    # Check temperature status and priority
    temp_status, priority = check_health_status(
        temp_f, patient["age"]
    )

    return {
        "name": patient["name"],
        "age": patient["age"],
        "weight_kg": weight_kg,
        "height_m": height_m,
        "temperature_f": temp_f,
        "bmi": bmi,
        "bmi_category": bmi_category,
        "temperature_status": temp_status,
        "priority": priority
    }


# 6. DISPLAY FORMATTED HEALTH REPORT

def display_report(patient_report):
    print("\n" + "-" * 50)
    print("Patient Name       :", patient_report["name"])
    print("Age                :", patient_report["age"])
    print("Weight             :", round(patient_report["weight_kg"], 2), "kg")
    print("Height             :", round(patient_report["height_m"], 2), "m")
    print("Temperature         :", round(patient_report["temperature_f"], 1), "F")

    if patient_report["bmi"] is None:
        print("BMI                : Not Available")
    else:
        print("BMI                :", round(patient_report["bmi"], 2))

    print("BMI Classification :", patient_report["bmi_category"])
    print("Temperature Status :", patient_report["temperature_status"])
    print("Priority           :", patient_report["priority"])
    print("-" * 50)


# 7. DEMONSTRATION TEST 1: NORMAL BMI

print("=" * 55)
print("PATIENT HEALTH SCREENING SYSTEM")
print("=" * 55)

print("\nTEST 1: NORMAL BMI TEST")
test_bmi = calculate_bmi(70, 1.75)
print("Weight: 70 kg")
print("Height: 1.75 m")
print("Calculated BMI:", round(test_bmi, 1))
print("BMI Classification:", classify_bmi(test_bmi))


# 8. DEMONSTRATION TEST 2: EXCEPTION HANDLING

print("\nTEST 2: EXCEPTION HANDLING TEST")
invalid_bmi = calculate_bmi(70, 0)
print("BMI result for height 0:", classify_bmi(invalid_bmi))


# 9. DEMONSTRATION TEST 3: BATCH PROCESSING
# Sample records: 3 patients using a list of dictionaries

patients = [
    {
        "name": "Patient A",
        "age": 35,
        "weight": 70,
        "weight_unit": "kg",
        "height_cm": 175,
        "temperature_c": 37.0
    },
    {
        "name": "Patient B",
        "age": 65,
        "weight": 150,
        "weight_unit": "lb",
        "height_cm": 160,
        "temperature_c": 38.0
    },
    {
        "name": "Patient C",
        "age": 45,
        "weight": 55,
        "weight_unit": "kg",
        "height_cm": 0,
        "temperature_c": 36.8
    }
]

print("\nTEST 3: BATCH PROCESSING")
print("Number of patients:", len(patients))

for patient in patients:
    report = process_patient(patient)
    display_report(report)

print("\nScreening completed successfully!")
