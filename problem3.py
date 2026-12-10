class Student:
    TUITION_RATES = {"I": 250, "O": 500, "X": 800, "G": 250}

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.strip().upper()
        self.enrolled_credits = enrolled_credits

    def calculate_tuition(self):
        rate = self.TUITION_RATES.get(self.district_code, self.TUITION_RATES["O"])
        return self.enrolled_credits * rate


def main():
    students = [
        Student("Mia", "Chen", "I", 12),
        Student("Leo", "Reed", "O", 12),
        Student("Sara", "Ali", "X", 12),
        Student("Noah", "Brooks", "G", 12),
    ]

    for student in students:
        print(f"{student.first_name} {student.last_name} ({student.district_code})")
        print(f"Credits: {student.enrolled_credits}")
        print(f"Tuition owed: ${student.calculate_tuition():,.2f}")
        print()


if __name__ == "__main__":
    main()
