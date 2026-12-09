#!/usr/bin/env python3
# Created by: Mignonne Gihozo
# Created on: 12/07/2026
# This program calculates the area of a triangle using the base and height provided by the user.


def calculate_area(base, height):
    # This function calculates and displays the area of a triangle.
    area = (height * base) * 0.5
    print(f"The area of this triangle is: {area} cm²")


def main():
    # This function gets the base and height from the user and validates input.
    print("This program calculates the area of a triangle.")

    # Get inputs as strings first so the program always asks for both
    base_str = input("Enter the base of the triangle (cm): ")
    height_str = input("Enter the height of the triangle (cm): ")

    try:
        base = float(base_str)
        height = float(height_str)

        if base <= 0 or height <= 0:
            print("Invalid input. Base and height must be positive numbers.")
        else:
            calculate_area(base, height)
    except ValueError:
        print("Invalid input. Please enter numeric values only.")


if __name__ == "__main__":
    main()
