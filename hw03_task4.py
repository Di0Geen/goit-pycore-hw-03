from datetime import datetime, timedelta
def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming_birthdays = []
    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)
        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        days_until_birthday = (birthday_this_year - today).days
        if 0 <= days_until_birthday <= 7:
            congratulation_date = birthday_this_year
            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })
    return upcoming_birthdays
users = [
    {"name": "Михайло Ковальчук", "birthday": "1997.04.30"},
    {"name": "Надія Козловець", "birthday": "1997.12.26"},
    {"name": "Сергій Мажоров", "birthday": "2002.04.17"},
    {"name": "Олександр Верцов", "birthday": "1997.03.28"},
    {"name": "Ольга Зайцева", "birthday": "2000.04.29"},
]
if __name__ == "__main__":
    upcoming_birthdays = get_upcoming_birthdays(users)
    print("Список привітань на цьому тижні:")
    for user in upcoming_birthdays:
        print(f"{user['name']} → {user['congratulation_date']}")