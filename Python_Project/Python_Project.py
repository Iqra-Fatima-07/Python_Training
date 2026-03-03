# Define a class for Hospital Management System
class HospitalManagementSystem:
    
    # Constructor method (automatically runs when object is created)
    def __init__(self):
        # List to store all patient records
        self.patients = []
        
        # List to store all doctor records
        self.doctors = []
        
        # List to store all appointment records
        self.appointments = []
        
        # List to store all payment/bill records
        self.payments = []

    # ==============================
    # PATIENT SECTION
    # ==============================

    # Function to add a new patient
    def add_patient(self):
        
        # Generate unique Patient ID (e.g., P1000, P1001...)
        pid = "P" + str(1000 + len(self.patients))
        
        # Take patient details as input
        name = input("Name: ")
        age = input("Age: ")
        gender = input("Gender: ")
        mobile = input("Mobile: ")

        # Store patient details inside patients list as dictionary
        self.patients.append({
            "id": pid,
            "name": name,
            "age": age,
            "gender": gender,
            "mobile": mobile,
            "status": "Admitted"   # Default status when patient is added
        })

        # Print generated Patient ID
        print("Patient ID:", pid)

    # ==============================
    # DOCTOR SECTION
    # ==============================

    # Function to add a new doctor
    def add_doctor(self):
        
        # Generate unique Doctor ID (e.g., D2000, D2001...)
        did = "D" + str(2000 + len(self.doctors))
        
        # Take doctor details as input
        name = input("Doctor Name: ")
        dept = input("Department: ")
        fee = int(input("Fee: "))  # Convert fee to integer

        # Store doctor details inside doctors list
        self.doctors.append({
            "id": did,
            "name": name,
            "dept": dept,
            "fee": fee
        })

        # Print generated Doctor ID
        print("Doctor ID:", did)

    # ==============================
    # APPOINTMENT SECTION
    # ==============================

    # Function to book an appointment
    def book_appointment(self):
        
        # Take patient and doctor ID from user
        pid = input("Patient ID: ")
        did = input("Doctor ID: ")
        day = input("Date: ")

        # Check if patient exists in patients list
        patient_exists = any(p["id"] == pid for p in self.patients)
        
        # Check if doctor exists in doctors list
        doctor_exists = any(d["id"] == did for d in self.doctors)

        # If patient not found, stop execution
        if not patient_exists:
            print("Invalid Patient ID")
            return

        # If doctor not found, stop execution
        if not doctor_exists:
            print("Invalid Doctor ID")
            return

        # Add appointment record
        self.appointments.append({
            "patient": pid,
            "doctor": did,
            "date": day
        })

        print("Appointment Confirmed")

    # ==============================
    # BILLING SECTION
    # ==============================

    # Function to generate bill
    def generate_bill(self):
        
        # Take patient and doctor ID
        pid = input("Patient ID: ")
        did = input("Doctor ID: ")

        # Validate patient existence
        patient_exists = any(p["id"] == pid for p in self.patients)
        
        # Validate doctor existence
        doctor_exists = any(d["id"] == did for d in self.doctors)

        # If invalid patient
        if not patient_exists:
            print("Invalid Patient ID")
            return

        # If invalid doctor
        if not doctor_exists:
            print("Invalid Doctor ID")
            return

        # Take additional charges
        room = int(input("Room Charge: "))
        medicine = int(input("Medicine Charge: "))

        # Initialize doctor fee variable
        fee = 0
        
        # Find doctor fee from doctors list
        for d in self.doctors:
            if d["id"] == did:
                fee = d["fee"]

        # Calculate total bill
        total = room + medicine + fee

        # Store bill details
        self.payments.append({
            "patient": pid,
            "doctor": did,
            "room": room,
            "medicine": medicine,
            "doctor_fee": fee,
            "total": total
        })

        # Print total amount
        print("Total Bill:", total)

    # ==============================
    # DISCHARGE SECTION
    # ==============================

    # Function to discharge a patient
    def discharge_patient(self):
        
        # Take patient ID
        pid = input("Patient ID: ")

        # Search patient in list
        for p in self.patients:
            if p["id"] == pid:
                # Update status
                p["status"] = "Discharged"
                print("Patient Discharged")
                return

        # If patient not found
        print("Invalid Patient ID")

    # ==============================
    # VIEW FUNCTIONS
    # ==============================

    # Display all patients
    def show_patients(self):
        for p in self.patients:
            print(p)

    # Display all doctors
    def show_doctors(self):
        for d in self.doctors:
            print(d)

    # Display all appointments
    def show_appointments(self):
        for a in self.appointments:
            print(a)

    # Display all bills
    def show_bills(self):
        for b in self.payments:
            print(b)


# ==============================
# MAIN PROGRAM
# ==============================

# Display welcome message
print("\n===== Welcome to Elite Hospital =====")

# Create object of HospitalManagementSystem class
hospital = HospitalManagementSystem()

# Infinite loop for menu-driven system
while True:

    # Display menu options
    print("\n1.Add Patient")
    print("2.Add Doctor")
    print("3.Book Appointment")
    print("4.Generate Bill")
    print("5.Discharge Patient")
    print("6.View Patients")
    print("7.View Doctors")
    print("8.View Appointments")
    print("9.View Bills")
    print("10.Exit")

    # Take user choice
    ch = input("Choice: ")

    # Call corresponding functions
    if ch == "1":
        hospital.add_patient()
    elif ch == "2":
        hospital.add_doctor()
    elif ch == "3":
        hospital.book_appointment()
    elif ch == "4":
        hospital.generate_bill()
    elif ch == "5":
        hospital.discharge_patient()
    elif ch == "6":
        hospital.show_patients()
    elif ch == "7":
        hospital.show_doctors()
    elif ch == "8":
        hospital.show_appointments()
    elif ch == "9":
        hospital.show_bills()
    elif ch == "10":
        print("\nThank you for visiting Elite Hospital")
        print("Get Well Soon 😊")
        break   # Exit the loop
    else:
        print("Wrong Choice")