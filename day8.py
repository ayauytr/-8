students = []

n = int(input("Студенттер санын енгізіңіз: "))

for i in range(n):
    name = input("Аты: ")
    group = input("Тобы: ")
    grade = float(input("Орташа бағасы: "))

    student = {
        "name": name,
        "group": group,
        "grade": grade
    }

    students.append(student)

print("\nСтуденттер тізімі:")

for student in students:
    print("Аты:", student["name"])
    print("Тобы:", student["group"])
    print("Бағасы:", student["grade"])
    print()