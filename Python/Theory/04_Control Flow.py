"""Conditional Statements"""
# Weather Logic
is_hot = False
is_cold = True

if is_hot:
    print("It's a hot day")
elif is_cold:
    print("It's a cold day")
else:
    print("It's a lovely day")

# Down Payment Exercise
price = 1000000
has_good_credit = True

if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price
print(f"Down payment: ${down_payment}")


#! Logical Operators: and, or, not
#! Comparison Operators: >, <, ==, !=, >=, <=




" Iteration: While and For Loops"
# Car Game with DRY implementation
command = ""
started = False
while True:
    command = input("> ").lower() # DRY: Normalise input once
    if command == "start":
        if started:
            print("Car is already started!")
        else:
            started = True
            print("Car started...")
    elif command == "stop":
        if not started:
            print("Car is already stopped!")
        else:
            started = False
            print("Car stopped.")
    elif command == "help":
        print("""
start - to start the car
stop - to stop the car
quit - to quit
        """)
    elif command == "quit":
        break
    else:
        print("I don't understand that...")