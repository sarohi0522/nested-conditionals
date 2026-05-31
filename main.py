medical_cause = input("did you have a medical cause? (Y/N): ").strip().upper()

if medical_cause == "Y":
    print("You are allowed to take the exam.")
else:
    atten = int(input(" Enter your attendence:  "))
    if atten >= 75:
        print("You are allowed to take the exam.")
    else:
        print("You are not allowed to take the exam.")