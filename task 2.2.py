def format_address(city, street, house, apartment=None):
    address = f"м. {city}, вул. {street}, буд. {house}"
    if apartment is not None:
        address += f", кв. {apartment}"
    return address
print(format_address("Київ", "Хрещатик", "1"))
