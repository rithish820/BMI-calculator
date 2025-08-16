def calculate_bmi(weight, height):
    
    bmi = weight / (height ** 2)

    if bmi < 19.5:
        category = ("Underweight")
    elif 19.5 <= bmi < 25:
        category = ("Normal weight")
    elif 25 <= bmi < 35:
        category = ("Overweight")
    else:
        category = ("Obese")

    return bmi, category


def main():
    print("Welcome to the BMI Calculator and you can see your weight here!")
    try:
        weight = float(input("Enter your weight in kilograms: "))
        height = float(input("Enter your height in meters: "))
        if weight <= 0 or height <= 0:
            print("Weight and height must be positive values.")
            return

        bmi, category = calculate_bmi(weight, height)

        print(f"\nYour BMI is: {bmi:.2f}")
        print(f"Category: {category}")

    except ValueError:
        print("Invalid input! Please enter numbers only and the words are not acceptable sorry")


if __name__ == "__main__":
    main()
