medical_cause = input("did you have a medical cause y or n? ")
attendance = int(input("enter the attendance of the student: "))

if medical_cause == 'y':
    print("yu are allowed to sit in the exam")
else:
    if attendance >= 75:
        print("you are allowed to sit in the exam")
    else:
        print("you are not allowed to sit in the exam")    
