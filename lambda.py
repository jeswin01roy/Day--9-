z= lambda x,y:x+y
print("sum is:",z(2,3))
#product of 3 numbers
p= lambda x,y,z:x*y*z
print("product is:",p(2,3,6))
#squre of numbers
s= lambda x:x*x
print("square is:",s(9))
#peremeter of circle
per= lambda r: 2 * 3.14 * r
print("peremeter of circle is:",per(6))
#area of triangle
a= lambda b,h: .5 * b * h
print("area of triangle is:",a(2,4))
#average of 5 numbers
avg= lambda a,b,c,d,e : (a+b+c+d+e)/5
print("average is:",avg(4,5,2,4,2))
#squrt of numbers
sq= lambda x,:x**.5
print("squre root is:",sq(36))
#full name of a person
name= lambda f_name,n_name,l_name:f_name+n_name+l_name
print("name is:",name("jeswin"," roy"," mathew"))
#elegible to vote or not
check = lambda age:"eligible" if age>18 else "not eligible"
print(check(21))
age= lambda age:2026-age
print(age(2003))
