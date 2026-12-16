# grade calculator

score = float(input("Enter the score of the candidate : "))


grade = ""
if (score <0 or score>100):
    print("Please enter a valid score")
elif (score >= 90):
    grade ="A+"
    print(f"For the score {score}, the grade is {grade}")
elif (score >= 80):
    grade = "A"
    print(f"For the score {score}, the grade is {grade}")
elif (score >= 70):
    grade = "B+"
    print(f"For the score {score}, the grade is {grade}")
elif (score >= 50):
    grade = "B"
    print(f"For the score {score}, the grade is {grade}")
elif (score >= 35):
    grade = "C"
    print(f"For the score {score}, the grade is {grade}")
else:
    print(" sorry the candidate failed")

