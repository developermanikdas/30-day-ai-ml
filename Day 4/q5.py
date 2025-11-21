n = abs(int(input("Enter a number: ")))

sum = 0

while n > 0:
    last_digit = n%10
    n = n//10
    sum+=last_digit
    
print(sum)