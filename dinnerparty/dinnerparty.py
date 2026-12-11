import random
print("Enter the number of friends joining (including you):")
n = int(input())

if n <= 0:
    print("No one is joining for the party")
else:
    print("Enter the name of every friend (including you), each on a new line:")
    friends = {input(): 0 for _ in range(n)}
    print('Enter the total amount:')
    total = float(input())
    print('Do you want to use the "Who is lucky?" feature? Write Yes/No:')
    answer = input()
    if answer == 'Yes' or answer == 'yes':
        lucky = random.choice(list(friends.keys()))
        print(f"{lucky} is the lucky one!")
        share = round(total / (n-1), 2) if n>1 else 0
        friends = {name: (0 if name == lucky else share) for name in friends}
    else:
        print('No one is going to be lucky')
        share =round(total / n, 2)
        friends = {name : share for name in friends}
    print(friends)