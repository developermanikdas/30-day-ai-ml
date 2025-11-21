# n = input("Enter a number: ")

# for i in n:
#     print(i)


n = int(input("Enter a number: "))

while n > 0:
    last_digit = n%10
    print("Last Digit: ", last_digit)
    print("N is " ,n)
    n = n//10