num = input("Enter a decimal number: ")

# Split based on the decimal point
parts = num.split('.')

integer_part = parts[0]
fractional_part = '.' + parts[1] if len(parts) > 1 else ''

print("Integer part:", integer_part)
print("Fractional part:", fractional_part)
