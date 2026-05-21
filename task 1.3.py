from datetime import datetime
def show_datetime():
    now = datetime.now()
    formatted_str = now.strftime("Сьогодні: %d.%m.%Y, час: %H:%M")
    print(formatted_str)
show_datetime()