p = int(input("Enter principal amount: "))
r = int(input("Enter annual interest rate in decimal: "))
n = int(input("Enter the number of times interest is paid each year: "))
t = int(input("Enter time in years: "))

FV = p*(1+r/n)**(n*t)

print(f"The future value of the principal amount {p}, rate of interest {r}, and number of years {t} is {FV}")