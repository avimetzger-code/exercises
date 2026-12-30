is_online = True
has_access = False

print(f"The result of 'is_oline' is: {is_online}.\nThe result of 'has_access' is: {has_access}.")

print(f"\nThe result of 'is_online' or 'has_access' is: {is_online or has_access}.")

status = False

print(f"\nThe result of not 'status' is: {not(status)}.")

age = 20
has_id = True

print(f"\nEntry Permit: {age >= 18 and has_id}.")

level = 3

print(f"\nThe 'level' between 1 and 5: {level >= 1 and level <= 5}.")

a = 0
b = "hello"
c = ""

print(f"\nThe Boolean value of 'a' is: {bool(a)}.\nThe Boolean value of 'b' is: {bool(b)}.\nThe Boolean value of 'c' is: {bool(c)}.")

x = None
y = 42
print(f"\n{y or x}          # returned the value of 'y', bcause the value of 'x' is nothing.")

username =""
default = "guest"
print(f"\nThe fine username: {username or default}")
print("\n", True and False or True)
print("\n", True and (False or True))

score = 75
print(f"\nThe 'score' is between 60 and 100: {score >= 60 and score <= 100}")