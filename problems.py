name ="Alex" 
print("Hello,"+name+"!")

x = 4
y = 5.32
print(type(x),type(y))

a=b=10
print(a,b)
x,y=1,2
print(x,y)

a,b="first","second"
a,b=b,a
print(a,b)

print(10+5,10-3,4*7)
print(15/4,15//5)

print(17%5)
print((17%5)%2==0)
n=8
print(n%2==0)

print(2**10)
print(3**2)

print(5==5,3 !=4)
print(10<20,7>=7)

print(True and False)
print(True or False, not False)

print(3 in [1, 2, 3])
print("ab" in "abc")

a = 1000
b = 1000
print(a == b, a is b)

n=10
n+=5
n-=3
print(n)

print("ab"*3)

n=15
print(10<=n<=20)

age = 20
is_adult = age >= 18
print(is_adult)

n = 4
label = "even" if n % 2 == 0 else "odd"
print(label)