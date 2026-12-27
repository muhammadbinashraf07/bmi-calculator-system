def calculate_bmi(weight_kg: float, height_m: float) -> tuple[float, str]:
    if height_m <= 0:
        raise ValueError("Height must be greater than zero.")

    bmi = weight_kg / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25.0:
        category = "Normal weight"
    elif bmi < 30.0:
        category = "Overweight"
    else:
        category = "Obesity"

    return bmi, category


def main() -> None:
    name = input("Enter your name (optional): ").strip()
    weight_kg = float(input("Enter weight in kg: "))
    height_m = float(input("Enter height in meters: "))

    bmi, category = calculate_bmi(weight_kg, height_m)

    if name:
        print(f"\nName: {name}")
    print(f"Your BMI is: {bmi:.2f}")
    print(f"Health Category: {category}")


if __name__ == "__main__":
    main()