basic_salary=float(input("enter the basic salary:"))
def hra(basic_salary):
    return 0.2*basic_salary
def da(basic_salary):
    return 0.1*basic_salary
def calculate_salary(basic_salary):
    hra_amount=hra(basic_salary)
    da_amount=da(basic_salary)
    gross_salary=basic_salary+hra_amount+da_amount
    return gross_salary
    print("basic salary:",basic_salary)
    print("gross salary",gross_salary)
