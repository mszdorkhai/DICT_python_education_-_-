import random

print("How many pencils would you like to use:")
while True:
    raw_pencils = input()
    if not raw_pencils.isdigit():
        print('The number of pencils should be numeric')
    elif int(raw_pencils) == 0:
        print('The number of pencils should be positive')
    else:
        pencils = int(raw_pencils)
        break


print('Who will be the first (John, Jack):')
while True:
    current_player = input()
    if current_player not in ('John', 'Jack'):
        print("Choose between 'John' and 'Jack'")
    else:
        break

while pencils > 0:
    print('|' * pencils)
    if current_player == "Jack":
        print("Jack's turn:")
        if pencils == 1:
            move = 1
        elif pencils % 4 == 0:
            move = 3
        elif pencils % 4 == 3:
            move = 2
        elif pencils % 4 == 2:
            move = 1
        else:
            move = random.randint(1, 3)
        print(move)
        pencils -= move
    else:
        print("John's turn!")
    while True:
        taken = input()
        if taken not in ("1", "2", "3"):
            print("Possible values: '1', '2', '3'")
        elif int(taken) > pencils:
            print("Too many pencils")
        else:
            pencils -= int(taken)
            break

    current_player = "Jack" if current_player == "John" else "John"

print(f"{current_player} won!")