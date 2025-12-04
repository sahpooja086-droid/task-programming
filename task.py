num = int(input("Enter a number: "))

if num % 3 == 0:
    if num % 5 == 0:
        print(num, "is a multiple of both 3 and 5.")
    else:
        print(num, "is a multiple of 3 but not 5.")
else:
    print(num, "is not a multiple of 3.")

