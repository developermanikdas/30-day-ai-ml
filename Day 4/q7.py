exit_word = "quit"

while True:
    s = input("Enter a number (or 'quit' to exit): ").strip()  
    if s.lower() == exit_word:
        break
    try:
        n = int(s)
    except ValueError:
        print("Please enter a valid integer or 'quit'.")
        continue
