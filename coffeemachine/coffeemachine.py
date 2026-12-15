class CoffeeMachine:
    RECIPES = {
        "1": (250, 0, 16, 4),
        "2": (350, 75, 20, 7),
        "3": (200, 100, 12, 6),
    }

    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.money = 550
        self.state = "action"
        self.running = True
        self._prompt()
    def _prompt(self):
        prompts = {
            "action": "Write action (buy, fill, take, remaining, exit):",
            "buy": "\nWhat do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:",
            "fill_water": "\nWrite how many ml of water do you want to add:",
            "fill_milk": "Write how many ml of milk do you want to add:",
            "fill_beans": "Write how many grams of coffee beans do you want to add:",
            "fill_cups": "Write how many disposable cups of coffee do you want to add:",
        }
        if self.state in prompts:
            print(prompts[self.state])

    def _print_state(self):
        print("\nThe coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money\n")

    def _make_coffee(self, choice):
        if choice == "back":
            print()
            return
        if choice not in self.RECIPES:
            return

        req_w, req_m, req_b, price = self.RECIPES[choice]
        if self.water < req_w:
            print("Sorry, not enough water!\n")
        elif self.milk < req_m:
            print('Sorry, not enough milk!\n')
        elif self.beans < req_b:
            print("Sorry, not enough coffee beans!\n")
        elif self.cups < 1:
            print("Sorry, not enough disposable cups!\n")
        else:
            print("I have enough resources, making you a coffee!\n")
            self.water -= req_w
            self.milk -= req_m
            self.beans -= req_b
            self.cups -= 1
            self.money += price

    def handle_input(self, user_input):
        if self.state == "action":
            if user_input == "buy":
                self.state = "buy"
            elif user_input == "fill":
                self.state = "fill_water"
            elif user_input == "take":
                print(f"\nI gave you {self.money}\n")
                self.money = 0
            elif user_input == "remaining":
                self._print_state()
            elif user_input == "exit":
                self.running = False
                return
        elif self.state == "buy":
            self._make_coffee(user_input)
            self.state = "action"
        elif self.state == "fill_water":
            self.water += int(user_input)
            self.state = "fill_milk"
        elif self.state == "fill_milk":
            self.milk += int(user_input)
            self.state = "fill_beans"
        elif self.state == "fill_beans":
            self.beans += int(user_input)
            self.state = "fill_cups"
        elif self.state == "fill_cups":
            self.cups += int(user_input)
            print()
            self.state = "action"

        self._prompt()


machine = CoffeeMachine()
while machine.running:
    machine.handle_input(input())
