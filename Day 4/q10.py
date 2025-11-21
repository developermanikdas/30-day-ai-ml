secret_number = int(input("Enter the secret number "))

while True:
    guess = int(input("Enter a number "))
    if guess > secret_number:
        print("Too high")
    elif guess < secret_number:
        print("Too Low")        
    else:
        print("Correct")
        break