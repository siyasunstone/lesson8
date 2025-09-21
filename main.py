medical_caues=input("did you have any medical caues y or n:")
attend=int(input("enter the attendance of the student: "))
if medical_caues=="y":
    print(" you are allowed")
else:
    if attend>=75:
      print("allowed")
    else:
       print("not allowed")

    