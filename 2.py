school = {
    "teachers": {
        "Oleh": {"lessons": 0, "earnings": 0},
        "Anna": {"lessons": 0, "earnings": 0},
    },
    "students": {},
}


def add_student(name):
    if name not in school["students"]:
        school["students"][name] = {"lessons": []}
    else:
        print("Student already exists")


def add_teacher(name):
    if name not in school["teachers"]:
        new_teacher = {name: {"lessons": 0, "earnings": 0}}
        school["teachers"].update(new_teacher)
    else:
        print("Student already exists")


def book_lesson(student_name, teacher_name, price):

    if student_name not in school["students"]:
        print("Student not found")
        return

    if teacher_name not in school["teachers"]:
        print("Teacher not found")
        return

    lesson = {"teacher": teacher_name, "price": price}

    school["students"][student_name]["lessons"].append(lesson)

    school["teachers"][teacher_name]["lessons"] += 1
    school["teachers"][teacher_name]["earnings"] += price


def calculate_school_income():
    total = 0
    for teacher in school["teachers"]:
        total += school["teachers"][teacher]["earnings"]
    return total


def get_top_teacher():
    top_teacher = None
    max_lessons = 0

    for teacher in school["teachers"]:
        lessons = school["teachers"][teacher]["lessons"]

        if lessons > max_lessons:
            max_lessons = lessons
            top_teacher = teacher

    return top_teacher


def print_stats():

    print("----- TEACHERS -----")
    for teacher in school["teachers"]:
        data = school["teachers"][teacher]
        print(teacher, "| lessons:", data["lessons"], "| earnings:", data["earnings"])

    print("\n----- STUDENTS -----")
    for student in school["students"]:
        lessons_count = len(school["students"][student]["lessons"])
        print(student, "| lessons booked:", lessons_count)

    print("\nTotal school income:", calculate_school_income())


def get_student_lessons(name):
    if name in school["students"]:
        return school["students"][name]["lessons"]
    return None


def get_teacher_earnings(name):
    if name in school["teachers"]:
        return school["teachers"][name]["earnings"]
    return None


def get_top_2_teachers():
    teachers_list = []

    for teacher in school["teachers"]:
        lessons = school["teachers"][teacher]["lessons"]
        teachers_list.append((teacher, lessons))

    teachers_list.sort(key=lambda x: x[1], reverse=True)

    return teachers_list


# add_student("Ivan")

# book_lesson("Bohdan", "Oleh", 500)
# book_lesson("Ivan", "Anna", 400)
# book_lesson("Bohdan", "Oleh", 500)

# print_stats()

# print("\nTop teacher:", get_top_teacher())
# print("Top 2 teachers:", get_top_2_teachers())
# print(get_teacher_earnings("Oleh"))
# print(get_top_2_teachers())
# print(get_student_lessons('Ivan'))

restaurant = {
    "tabel": {
        1: {"seats": 2, "reservation": ["Bohdan", "20:00"]},
        2: {"seats": 4, "reservation": ["Stas", "19:00"]},
        3: {"seats": 6, "reservation": ["Ivan", "18:00"]},
    }
}


def reserve_table(table_id, name, time):
    if table_id in restaurant["tabel"]:
        restaurant["tabel"][table_id]["reservation"] = [name, time]
    else:
        print("Table not found")


reserve_table(1, "Oleh", "21:00")
print(restaurant["tabel"][1])


def table_available(table_id, time):
    if table_id in restaurant["tabel"]:
        reservation = restaurant["tabel"][table_id]["reservation"]
        if reservation[1] == time:
            return print("Table is not available")
    return print("Table is available")


table_available(2, "19:00")

table_available(2, "08:00")


def get_table_reservations(table_id):
    if table_id in restaurant["tabel"]:
        return print(restaurant["tabel"][table_id]["reservation"])

    return print("Table not found")


get_table_reservations(2)
get_table_reservations(4)


def find_table_for_people(people_count, time):
    for table_id in restaurant["tabel"]:
        table = restaurant["tabel"][table_id]
        if table["seats"] >= people_count:
            reservation = table["reservation"]
            if reservation[1] != time:
                return print(
                    f"Table {table_id} is available for {people_count} people at {time}"
                )
    return print("Not available")


find_table_for_people(5, "18:00")


def calculate_occupancy(time):
    occupied_tables = 0
    total_tables = len(restaurant["tabel"])

    for table_id in restaurant["tabel"]:
        reservation = restaurant["tabel"][table_id]["reservation"]
        if reservation[1] == time:
            occupied_tables += 1

    occupancy_rate = (occupied_tables / total_tables) * 100
    return print(f"Occupancy at {time}: {occupancy_rate:.2f}%")


calculate_occupancy("17:00")
calculate_occupancy("13:00")
