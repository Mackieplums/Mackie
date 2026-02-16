def calculate_bmi(weight_kg, height_cm):
    #Convert height from cm to meters
    height_m = height_cm / 100

    # Avoid division by zero
    if height_m == 0:
        print("Height cannot be zero.")
        return
    

    #calculate BMI
    bmi = weight_kg / (height_m ** 2)

    # Determine BMI category
    if bmi < 18.5:
        categoray = "Underweight"
    elif bmi< 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    
    # Format Input
    weight_text = f"{weight_kg: .1f}kg"
    height_text = f"{round(height_cm)}cm"
    bmi_text = f"BMI={bmi: .19f}"

    # Display output
    print(f"Weight: {weight_text}")
    print(f"height: {height_text}")
    print(bmi_text)
    print(f"Category: {category}")

# Example usage
try:
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in cm: "))
    
    calculate_bmi(weight, height) #calls the function and passes variables

except ValueError:
    print("Invalid input. Please enter numeric values for weight and height.")