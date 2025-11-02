import csv
import random
from datetime import date
from faker import Faker
from pathlib import Path

fake = Faker(locale="uk_UA")

OUT = Path("employees.csv")
N = 500

male_patr = [
    "Олександрович","Іванович","Сергійович","Вікторович","Андрійович",
    "Павлович","Миколайович","Юрійович","Петрович","Богданович",
    "Дмитрович","Степанович","Романович","Арсенович","Ярославович",
    "Володимирович","Євгенович","Тарасович","Максимович","Олегович"
]

female_patr = [
    "Олександрівна","Іванівна","Сергіївна","Вікторівна","Андріївна",
    "Павлівна","Миколаївна","Юріївна","Петрівна","Богданівна",
    "Дмитрівна","Степанівна","Романівна","Арсенівна","Ярославівна",
    "Володимирівна","Євгенівна","Тарасівна","Максимівна","Олегівна"
]

def add_birthday():
    y = random.randint(1938, 2008)
    m = random.randint(1, 12)
    d = random.randint(1, 28)
    return date(y, m, d)

def create_person(gender: str):
    if gender == "Чоловіча":
        last = fake.last_name_male() if hasattr(fake, "last_name_male") else fake.last_name()
        first = fake.first_name_male() if hasattr(fake, "first_name_male") else fake.first_name()
        patronymic = random.choice(male_patr)
    else:
        last = fake.last_name_female() if hasattr(fake, "last_name_female") else fake.last_name()
        first = fake.first_name_female() if hasattr(fake, "first_name_female") else fake.first_name()
        patronymic = random.choice(female_patr)
    
    birth = add_birthday()
    city = fake.city()
    address = fake.street_address()
    phone = fake.phone_number()
    email = fake.email()
    job = fake.job()


    return {
        "Прізвище": last,
        "Ім’я": first,
        "По батькові": patronymic,
        "Стать": gender,
        "Дата народження": birth.isoformat(),
        "Посада": job,
        "Місто проживання": city,
        "Адреса проживання": address,
        "Телефон": phone,
        "Email": email,
    }

def main():
    genders = ["Чоловіча"] * int(N * 0.6) + ["Жіноча"] * (N - int(N * 0.6))
    random.shuffle(genders)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "Прізвище","Ім’я","По батькові","Стать","Дата народження",
                "Посада","Місто проживання","Адреса проживання","Телефон","Email"
            ],
        )
        writer.writeheader()
        for g in genders:
            writer.writerow(create_person(g))
    print(f"Ok. Створено файл {OUT}")

if __name__ == "__main__":
    main()