#age printing using lambda function
date= int(input("enter the year of birth:"))
age= lambda age:2026-age
print(age(date))

#bmi printing
h= float(input("enter the hight in meters:"))
w= float(input("enter the weight:"))
bmi=(w)/h
check = lambda bmi:"underweight" if bmi < 18.5 else "healthy" if 18.5 <= bmi <= 24.9 else "overweight"
print(check(bmi))