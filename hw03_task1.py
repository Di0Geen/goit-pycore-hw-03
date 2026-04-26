from datetime import datetime

def get_days_from_today(date):
    try:
        given_date = datetime.strptime(date.strip(), "%Y.%m.%d").date()
        today = datetime.today().date()
        difference = today - given_date
        return difference.days
    except ValueError:
        return "Неправильний формат дати. Використовуйте формат РРРР.ММ.ДД"

if __name__ == "__main__":
    print(f"Днів минуло: {get_days_from_today('2025.04.26')}")
    print(f"Днів до дати: {get_days_from_today('2026.05.01')}")