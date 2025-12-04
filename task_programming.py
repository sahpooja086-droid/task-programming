a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
 print("The largest number is: ", a)
elif b >= a and b >= c:
 print("The largest number is: ", b)
else:
 print("The largest number is: ", c)



#2
month = int(input("Enter month number (1-12): "))
months = {
    1: "January", 2: "February", 3: "March", 4: "April",
    5: "May", 6: "June", 7: "July", 8: "August",
    9: "September", 10: "October", 11: "November", 12: "December"
}

print(months.get(month, "Invalid month number!"))



#3
a=int(input('Enter the first number:'))
b=int(input('Enter the second number:'))
print("Before swapping: a =", a, ", b =", b)
temp = a
a = b
b = temp
print("After swapping: a =", a, ", b =", b)



#4
age=int(input("Enter your age: "))
member= input("Do you have a membership card? (yes/no): ").lower()
if age < 12:
    print("Ticket is free.")
else:
    if age <= 60:
        if member == "yes":
            print("Ticket price: Rs. 150")
        else:
            print("Ticket price: Rs. 200")
    else:
        print("Ticket price: Rs. 100")



#5
units = int(input("Enter electricity usage in units: "))
if units < 100:
    cost = units * 5

elif units <= 300:
    cost = 100 * 5
    cost += (units - 100) * 8

else:
    cost = 100 * 5
    cost += 200 * 8
    cost += (units - 300) * 10

print("Total Electricity Bill: Rs", cost)



#6

player1 = input("Player 1, enter your move (rock, paper, scissors): ").lower()
player2 = input("Player 2, enter your move (rock, paper, scissors): ").lower()

# Determine the winner using nested if-else
if player1 == "rock":
    if player2 == "rock":
        print("It's a tie!")
    else:
        if player2 == "paper":
            print("Player 2 wins!")
        else:  
            print("Player 1 wins!")

elif player1 == "paper":
    if player2 == "paper":
        print("It's a tie!")
    else:
        if player2 == "scissors":
            print("Player 2 wins!")
        else:  
            print("Player 1 wins!")

elif player1 == "scissors":
    if player2 == "scissors":
        print("It's a tie!")
    else:
        if player2 == "rock":
            print("Player 2 wins!")
        else:  
            print("Player 1 wins!")

else:
    print("Invalid input from Player 1!")



#7

a = int(input("Enter number of students in class 1: "))
b = int(input("Enter number of students in class 2: "))
c = int(input("Enter number of students in class 3: "))

desks_a = a // 2 + a % 2
desks_b = b // 2 + b % 2
desks_c = c // 2 + c % 2
total_desks = desks_a + desks_b + desks_c
print("The smallest number of desks needed:", total_desks)



8
current_floor = 5
requested_floor = int(input("Enter the floor you want to go to: "))

if requested_floor > current_floor:
    print("Lift should go up.")
elif requested_floor < current_floor:
    print("Lift should go down.")
else:
    print("Lift is already at the current floor.")




9
num = int(input("Enter a number: "))
if num > 0:
    if num % 2 == 0:
        print("The number is positive and even.")
    else:
        print("The number is positive and odd.")
else:
    print("The number is not positive.")


10
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("The greater number is:", a)
elif b > a:
    print("The greater number is:", b)
else:
    # a == b
    print("Both numbers are equal.")
    if a > 0:
        print("The number is positive.")
    elif a < 0:
        print("The number is negative.")
    else:
        print("The number is zero.")


11
num = int(input("Enter a number: "))
if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0:
    print("Fizz")
elif num % 5 == 0:
    print("Buzz")
else:
    print(num)




#12 
import random
num = random.randint(0, 5)
print("Random number generated:", num)
if num == 0:
    print("Flamingos turn pink from eating shrimp.")
elif num == 1:
    print("The only food that doesn't spoil is honey.")
elif num == 2:
    print("Shrimp can only swim backwards.")
elif num == 3:
    print("A taste bud's life span is about 10 days.")
elif num == 4:
    print("It is impossible to sneeze while sleeping.")
else:  # num == 5
    print("It is illegal to sing off-key in North Carolina.")


#13

total_amount = float(input("Enter total purchase amount: "))
is_member = input("Are you a member? (True/False): ")

if is_member == "True":
    is_member = True
else:
    is_member = False
if total_amount > 1000:
    if is_member:
        discount = 0.20   # 20% discount
    else:
        discount = 0.10   # 10% discount
else:
    discount = 0.0        # no discount

# Final amount
final_amount = total_amount - (total_amount * discount)
print("Final amount to pay: Rs", final_amount)



#14
earth_weight = float(input("Enter your weight on Earth (kg): "))
planet = int(input("Enter planet number (1-7): "))
planets = {
    1: ("Mercury", 0.38),
    2: ("Venus", 0.91),
    3: ("Mars", 0.38),
    4: ("Jupiter", 2.53),
    5: ("Saturn", 1.07),
    6: ("Uranus", 0.89),
    7: ("Neptune", 1.14)
}
if planet in planets:
    planet_name, gravity = planets[planet]
    new_weight = earth_weight * gravity
    print(f"Your weight on {planet_name} would be: {new_weight:.2f} kg")
else:
    print("Invalid planet number")



#15
# Accept marks of four subjects
m1 = float(input("Enter marks of subject 1: "))
m2 = float(input("Enter marks of subject 2: "))
m3 = float(input("Enter marks of subject 3: "))
m4 = float(input("Enter marks of subject 4: "))

# Calculate total and percentage
total = m1 + m2 + m3 + m4
percentage = (total / 400) * 100

print(f"\nTotal Marks = {total}")
print(f"Percentage = {percentage:.2f}%")

# Determine grade
if percentage > 70:
    print("Grade: Distinction")
elif percentage > 60:
    print("Grade: First Division")
elif percentage > 40:
    print("Grade: Pass")
else:
    print("Grade: Fail")


#16

cost_price = float(input("Enter the cost price of the bike (Rs): "))
if cost_price > 100000:
    tax_rate = 0.15
elif cost_price > 50000:
    tax_rate = 0.10
else:
    tax_rate = 0.05
road_tax = cost_price * tax_rate
print(f"Road tax to be paid: Rs {road_tax:.2f}")



#17

salary = float(input("Enter your salary (Rs): "))
years = float(input("Enter your years of service: "))
if years > 10:
    bonus_rate = 0.10  # 10%
elif years >= 6:
    bonus_rate = 0.08  # 8%
else:
    bonus_rate = 0.05  # 5%
bonus = salary * bonus_rate
print(f"Bonus to be given: Rs {bonus:.2f}")


#18

score = float(input("Enter your subject score: "))
if score > 90:
    print("Congratulations! Excellent performance.")
elif 50 <= score <= 90:
    print("Good effort! You can improve further.")
else:
    print("You need to retake the course.")



#19

age = int(input("Enter your age: "))
degree = input("Do you have a degree? (yes/no): ").lower()
experience = float(input("Enter your work experience in years: "))
if age < 18:
    print("Not Eligible. Age must be 18 or above.")
elif degree != "yes":
    print("Not Eligible. Degree required.")
elif experience > 3:
    print("Highly Eligible.")
elif 1 <= experience <= 3:
    print("Eligible.")
else:  # experience < 1
    print("Under Review.")



#20

age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days worked: "))
if 18 <= age < 30:
    if gender == 'M':
        wage_per_day = 700
    elif gender == 'F':
        wage_per_day = 750
    else:
        print("Invalid gender entered.")
        exit()
elif 30 <= age <= 40:
    if gender == 'M':
        wage_per_day = 800
    elif gender == 'F':
        wage_per_day = 850
    else:
        print("Invalid gender entered.")
        exit()
else:
    print("Age not in eligible range (18-40).")
    exit()
total_wages = wage_per_day * days
print(f"Total wages to be paid: Rs {total_wages}")



#21

is_valid = True
balance = 50000
correct_pin = 123

# Check if card is valid
if is_valid:
    pin = int(input("Enter your 4-digit PIN: "))
    
    if pin == correct_pin:
        print("\nATM Menu:")
        print("1. Withdraw")
        print("2. Check Balance")
        print("3. Exit")
        
        option = int(input("Select an option (1-3): "))
        
        if option == 1:  # Withdraw
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print(f"Withdrawal successful! Current balance: Rs {balance:.2f}")
            else:
                print("Insufficient balance!")
        else:
            if option == 2:  # Check Balance
                print(f"Your current balance is: Rs {balance:.2f}")
            else:
                if option == 3:  # Exit
                    print("Thank you for visiting.")
                else:  # Invalid option
                    print("Invalid option selected!")
    else:
        print("Incorrect PIN! Access denied.")
else:
    print("Invalid card! Please check your card.")



#22

print("Welcome to the Magic Forest")
# First choice
direction = input("Do you want to go 'north' or 'south'? ").lower()
if direction == "south":
    print("Game Over")
elif direction != "north":
    print("Invalid choice! Game Over")
else:
    # Second choice
    choice1 = input("Do you want to 'cross the river' or 'follow the path'? ").lower()
    
    if choice1 == "cross the river":
        print("Game Over")
    elif choice1 != "follow the path":
        print("Invalid choice! Game Over")
    else:
        # Third choice
        choice2 = input("Choose between 'fairy', 'ogre', or 'elf': ").lower()
        
        if choice2 == "elf":
            print("You Win")
        elif choice2 == "fairy" or choice2 == "ogre":
            print("Game Over")
        else:
            print("Invalid choice! Game Over")



#23

print("Welcome to the Haunted House")
direction = input("Do you want to go 'upstairs' or 'downstairs'? ").lower()
if direction == "downstairs":
    print("Game Over")
elif direction == "upstairs":
    choice1 = input("Do you want to 'enter the room' or 'stay outside'? ").lower()
    
    if choice1 == "enter the room":
        print("Game Over")
    elif choice1 == "stay outside":
        choice2 = input("Choose between 'ghost', 'vampire', or 'werewolf': ").lower()
        
        if choice2 == "werewolf":
            print("You Win")
        elif choice2 == "ghost" or choice2 == "vampire":
            print("Game Over")
        else:
            print("Invalid choice! Game Over")
    else:
        print("Invalid choice! Game Over")
else:
    print("Invalid choice! Game Over")





















