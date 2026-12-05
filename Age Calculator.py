
from datetime import date, datetime
from calendar import monthrange

print("================================")
print("       AGE CALCULATOR")
print("================================")

# Taking date of birth from user
dob_input = input("Enter your DOB (DD-MM-YYYY): ")

try:
    dob = datetime.strptime(dob_input, "%d-%m-%Y").date()
    today = date.today()

    if dob > today:
        print("Invalid Date of Birth!")

    else:
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        if days < 0:
            months -= 1

            previous_month = today.month - 1 or 12
            previous_year = today.year if today.month > 1 else today.year - 1

            days += monthrange(previous_year, previous_month)[1]

        if months < 0:
            years -= 1
            months += 12

        print("\n========== RESULT ==========")
        print("Date of Birth:", dob)
        print("Your Age:", years, "Years,", months,
              "Months and", days, "Days")

except ValueError:
    print("Invalid date format! Please use DD-MM-YYYY.")
