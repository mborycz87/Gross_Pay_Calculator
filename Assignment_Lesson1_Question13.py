employees = {
    "Alice":   {"hours": 45, "rate": 3500, "is_manager": True},
    "Bob":     {"hours": 38, "rate": 2800, "is_manager": False},
    "Charlie": {"hours": 50, "rate": 4200, "is_manager": False},
    "Diana":   {"hours": 40, "rate": 5000, "is_manager": True},
}

# Your solution here
#1 Calculate gross pay for each employee: regular hours (up to 40) x rate, plus overtime hours (above 40) x rate x 1.5
print("1)")
for person, description in employees.items():
    hours_worked = int(input(f"How long did {person} work this week?"))
    if "hours" in description:
        if hours_worked <= 40:
            gross_pay = description["hours"] * hours_worked
            print(f"{person} made ${gross_pay:,.2f} this week.")
        elif hours_worked > 40:
            over_time_pay =  (hours_worked - 40) * (description["hours"] * 1.5)
            normal_pay = description["hours"] * 40
            gross_pay = over_time_pay + normal_pay
            print(f"{person} made ${gross_pay:,.2f} this week.")

#2 Add a 10,000 management bonus to gross pay for employees where is_manager is True.
print("2)")
for person, description in employees.items():
    hours_worked = int(input(f"How long did {person} work this week?"))
    if "hours" in description:
        if hours_worked <= 40 and description["is_manager"] == False:
            gross_pay = description["hours"] * hours_worked
            print(f"{person} made ${gross_pay:,.2f} this week.")
        elif hours_worked <= 40 and description["is_manager"] == True:
            manager_pay = 10_000
            gross_pay = description["hours"] * hours_worked + manager_pay
            print(f"{person} made ${gross_pay:,.2f} this week.")
        elif hours_worked > 40 and description["is_manager"] == False:
            over_time_pay =  (hours_worked - 40) * (description["hours"] * 1.5)
            normal_pay = description["hours"] * 40
            gross_pay = over_time_pay + normal_pay
            print(f"{person} made ${gross_pay:,.2f} this week.")
        elif hours_worked > 40 and description["is_manager"] == True:
            over_time_pay =  (hours_worked - 40) * (description["hours"] * 1.5)
            normal_pay = description["hours"] * 40
            manager_pay = 10_000
            gross_pay = over_time_pay + normal_pay + manager_pay
            print(f"{person} made ${gross_pay:,.2f} this week.")
        #print(f"{person} made ${gross_pay:,.2f} this week.")
            
 #3 Print a formatted pay summary for each employee showing: name, regular pay, overtime pay, bonus, and total pay           
