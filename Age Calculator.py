from datetime import date

day = int(input("Enter your Birth Date:"))
month = int(input("Enter your Birth Month:"))
year = int(input("Enter your Birth Year:"))

today = date.today()
dob = date(year,month,day)

days = today.day - dob.day
months = today.month - dob.month
years = today.year - dob.year

if days < 0:
    months -= 1 
    previous_month = today.month - 1

    if previous_month == 0:
        previous_month = 12
        previous_year = today.year - 1
    else:
        previous_year = today.year

    days += (date(previous_year, previous_month + 1, 1)
             - date(previous_year, previous_month, 1)).days

if months < 0:
    years -= 1
    months += 12

print("Your Age Is -")
print("Years:", years)
print("Months:", months)
print("Days:", days)