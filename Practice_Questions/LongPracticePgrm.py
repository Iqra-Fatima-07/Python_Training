marks = int(input("Enter marks of student: "))
attendance = int(input("Enter Attendance of student: "))

if marks >= 40:
    print("student Passed")
    if marks >= 85 and attendance >= 90:
        print("Give scholarship and Hostel facility")
    elif marks >= 85 and attendance < 90:
        print("Give Scholarship And no Hostel facility")
    elif marks > 60 and marks < 85:
        print("Hostel only eligible")
    elif marks > 40 and marks < 50:
        print("No benefits")
else:
    print("Student Failed")
