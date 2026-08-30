# Name: Aliza Mohsin Sayyed
# Track: Python Programming
# Task: BMI Calculator

def calculate_bmi():
    print("--- BMI Calculator ---")
    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in meters (e.g., 1.65): "))

        bmi = weight / (height ** 2)
        print(f"\nYour BMI is: {bmi:.2f}")

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 24.9:
            category = "Normal Weight"
        elif bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"
        
        print(f"Category: {category}")

    except ValueError:
        print("Please enter valid numbers.")

calculate_bmi()
