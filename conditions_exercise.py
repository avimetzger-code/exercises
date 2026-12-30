user_age = int(input("Please enter your age: "))
if user_age >= 18:
    print("Can enter.")
else:
    print("Cannot enter.")

temperature = 38.2
if temperature > 37.5:
    print("\nHigh temperature.")
else:
    print("\nNormal temperature.")

user_num = int(input("\nPlease enter a number: "))
if user_num%2 == 0:
    print("Even number.")
else:
    print("Odd number.")

battery = 15
is_charging = True
if battery < 20 and is_charging:
    print("\nLow battery, charging now.")
elif battery < 20 and not(is_charging):
    print("\nLow battery, connect charger.")
else:
    print("\nBattery OK.")

password = input("\nPlease enter password: ")
if password == "python123":
    print("Access approved.")
else:
    print("Access denied.")

score = 72
if score >= 90:
    print("\nExcellent.")
elif score >= 75:
    print("\nGood.")
elif score >= 60:
    print("\nPass")
else:
    print("\nFail")

first_num = int(input("\nPlease enter a number: "))
second_num = int(input('Please enter another number: '))
if first_num > second_num:
    print("First is bigger.")
elif first_num < second_num:
    print("Second is bigger.")
else:
    print("Equal.")

fuel = 40
distance = 30
if fuel-distance >= 10:
    print("\nEnough fuel with reserve.")
elif fuel > distance:
    print("\nEnough fuel, low reserve.")
else:
    print("\nNot enough fuel.")

username = input("\nPleas enter username: ")
if not(username):
    print("Guest user.")
else:
    print("Hello.")

hour = 21
if hour < 0 or hour > 23:
    print("\nInvalid hour.")
elif hour < 12:
    print("\nMorning.")
elif hour < 18:
    print("\nAfternoon.")
else:
    print("\nEvening.")