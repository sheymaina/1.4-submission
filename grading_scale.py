def calculate_grade(score):
    if score >=88:
        return "A"
    elif score >=70:
        return "B"
    elif score >=60:
        return "C"
    elif score >=50:
        return "D"
    else:
        return "D"
    


mark = float(input("Enter your score"))
print("Your grade is", calculate_grade(mark))


