# print("hello world")

# color =  input("enter the color : ")


# if color == "red" :
#     print("stop")
# elif color == "yellow" :
#     print("ready")
# elif color == "green" :
#     print("go")
# else :
#     print("invalid color")

# # Q1 - Salary Final Tax Rate
# salary = float(input("Enter your salary: "))

# if salary < 30000:
#     tax_rate = 5
# elif salary <= 70000:
#     tax_rate = 15
# else:
#     tax_rate = 25

# tax_amount = salary * tax_rate / 100
# print(f"Salary: {salary}")
# print(f"Tax Rate: {tax_rate}%")
# print(f"Tax Amount: {tax_amount}")

# Q3 - Print digits of a number
# val = 0
# def print_digits(n):
#     digits = []
#     while n > 0:
#         digit = n % 10       # get the rightmost digit
#         digits.append(digit)
#         n = n // 10           # remove the rightmost digit
#     digits.reverse()          # reverse to get original order
#     print(digits)
#     for d in digits:
#         d += d
#         print(d)


# n = int(input("Enter a number: "))
# print_digits(n)

num = int(input("enter num :"))
a = 0
while num > 0 :
    n = num % 10 
    a += n
    num = num / 10

print("value of a : ", a)

