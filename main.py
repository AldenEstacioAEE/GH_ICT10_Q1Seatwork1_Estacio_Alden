# String Formatting
from pyscript import display, document

# String
first_name = 'Alden'

# String
last_name = 'Estacio'

# Integer
age = 15

# Float
height = 167

# List
favorite_countries = ["Japan", "Singapore", "Hong Kong"]

# Boolean
student_type = False

# Dictionary
my_profile = {
    "Favorite color": "Blue",
    "favorite car brand": "Ferrari",
    "shoe size": 10.5,
    "best friend": "me"
}

# Set
fruit_set = {'banana', 'pomelo', 'mango', 'apple', 'grape'}


display(
    f'Hi! I am {first_name} {last_name}. '
    f'I am {age} years old. My height is {height} cm. '
    f'And my favorite countries are {favorite_countries}. '
    f'The statement "I am a new student" is {student_type}. '
    f'Here are some things about me: {my_profile}. '
    f'These are my favorite fruits: {fruit_set}.',
    target='result'
)
