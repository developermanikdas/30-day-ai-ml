salary = float(input("Enter your salary: "))

tax_rate = 0

if salary <= 0:
    print("Invalid Salary")
elif 0 <salary <= 30000:
    tax_rate = 5
elif 30000 < salary <= 70000:
    tax_rate = 15
else:
    tax_rate = 25      
    
print(f"Tax rate is {tax_rate}")