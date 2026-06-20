SUBJECTS = [
    "Основы программирования",
    "Git",
    "Базы данных",
    "Веб-разработка"
]

def print_subjects():
    print("\nДисциплины:")
    for i, subject in enumerate(SUBJECTS, start=1):
        print(f"{i}. {subject}")