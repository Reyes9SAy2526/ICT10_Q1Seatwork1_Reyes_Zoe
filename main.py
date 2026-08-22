from pyscript import display  # type: ignore

# String
name = "Zoe Elise S. Reyes"

# Integer
age = 15

# Float
height1 = 160.02

# List
countries_to_visit = ["Sweden", "Ireland", "United States of America"]

# Boolean
student_type = False

# Dictionary
student_info = {
    "color": "Red",
    "car_brand": "BMW",
    "shoe_size": 8,
    "best_friend": "Ava"
}

# Set
favorite_fruits = {"Mango", "Banana", "Apple", "Avocado", "Orange"}

# Tuple
days_of_the_week = ("Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday")

display(name, target="name-target")
display(age, target="age-target")
display(height1, target="height-target")
display(str(countries_to_visit), target="countries-target")
display(student_type, target="student-target")

display(student_info["color"], target="color-target")
display(student_info["car_brand"], target="car-target")
display(student_info["shoe_size"], target="shoe-target")
display(student_info["best_friend"], target="friend-target")

display(str(favorite_fruits), target="fruits-target")
display(str(days_of_the_week), target="days-target")