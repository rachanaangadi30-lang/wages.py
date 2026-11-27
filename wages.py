def calculate_wages():
    print("---Construction Worker Wage Calculator---")
    name = input("Enter employee's name: ").strip()
    daily_wage = float(input("Enter daily wage (Rs.): "))
    working_days = int(input("Enter number of working days: "))

    total_wages = daily_wage * working_days

    print("\n---Payment Details---")
    print(f"Employee Name : {name}")
    print(f"Daily Wage : Rs. {daily_wage:.2f}")
    print(f"Working Days : {working_days}")
    print(f"Total Wages : Rs. {total_wages:.2f}")

if __name__ == "__main__":
    calculate_wages()