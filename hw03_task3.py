import re
def normalize_phone(phone_number):
    cleaned = re.sub(r"[^\d+]", "", phone_number)
    if cleaned.startswith("+"):
        return cleaned

    if cleaned.startswith("380"):
        return "+" + cleaned

    return "+38" + cleaned

raw_numbers = [
    "097\t123 4567",
    "(095) 234-5678\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38090 111 22 11   ",
]
if __name__ == "__main__":
    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Номери телефонів для SMS-розсилки:", sanitized_numbers)