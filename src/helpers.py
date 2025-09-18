# src/helpers.py

import random
import string

def generate_courier_data():
    def generate_random_string(length=10):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))

    login = generate_random_string()
    password = generate_random_string()
    first_name = generate_random_string()

    return {
        "login": login,
        "password": password,
        "firstName": first_name
    }