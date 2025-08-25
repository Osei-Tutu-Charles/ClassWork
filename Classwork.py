def calculate_cgpa():
    total_point = 0
    total_credit = 0

    n = int(input("Enter the number of your course:\n"))

    for i in range(1, n + 1):
        print(f"\nCourse {i}:")

        grade_point = float(input("Enter your grade point: "))
        credit_hours = float(input("Enter your credit hours: "))

        total_point = grade_point * credit_hours
        total_credit = credit_hours
    if total_credit < 1:
        print("Error: CREDIT HOURS CANNOT BE LESS THAN ONE(1)")
    else:
        CGPA = total_point / total_credit
        print(f"\nYour CGPA : {CGPA : 2f}")        

        

calculate_cgpa()