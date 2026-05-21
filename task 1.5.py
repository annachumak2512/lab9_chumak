def calculate_age(birth_year):
    age = 2024 - birth_year

    if 11 <= age % 100 <= 19:
        suffix = "років"
    elif age % 10 == 1:
        suffix = "рік"
    elif age % 10 in [2, 3, 4]:
        suffix = "роки"
    else:
        suffix = "років"
    print(f"Ваш вік: {age} {suffix}")

calculate_age(2000)
calculate_age(2010)
calculate_age(1995) 