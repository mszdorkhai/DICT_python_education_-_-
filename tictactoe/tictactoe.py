def print_grid(grid):
    print("---------")
    for row in grid:
        print(f"| {' '.join(row)} |")
    print("---------")

def check_winner(grid, player):
    lines = [
        grid[0], grid[1], grid[2],
        [grid[0][0], grid[1][0], grid[2][0]],
        [grid[0][1], grid[1][1], grid[2][1]],
        [grid[0][2], grid[1][2], grid[2][2]],
        [grid[0][0], grid[1][1], grid[2][2]],
        [grid[0][2], grid[1][1], grid[2][0]],
    ]
    return [player, player, player] in lines

current_player = "X"
moves = 0

grid = [[" " for _ in range(3)] for _ in range(3)]
print_grid(grid)

while True:
    coords = input("Enter the coordinates: ").split()
    if len(coords) != 2 or not all(c.isdigit() for c in coords):
        print('You should enter numbers!')
        continue
    r, c = int(coords[0]), int(coords[1])
    if not (1 <= r <= 3 and 1 <= c <= 3):
        print("Coordinates should be from 1 to 3")
        continue
    if grid[r - 1][c - 1] != ' ':
        print("This cell is occupied! Choose another one!")
        continue
    grid[r -1][c - 1] = current_player
    moves +=1
    print_grid(grid)

    if check_winner(grid, current_player):
        print(f"{current_player} wins")
        break
    if moves == 9:
        print("Draw")
        break

    current_player = "O" if current_player == "X" else "X"