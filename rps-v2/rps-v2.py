import random

choices_map = {"r": "Rock", "p": "Paper", "s": "Scissors"}
choices_val = ["r", "p", "s"]
choices_name = ["Rock", "Paper", "Scissors"]
binary_choice = ["y", "n"]

print("|" * 75)
print("ROCK PAPER SCISSORS - v2")
print("Rock = 'r', Paper = 'p', Scissors = 's'")
print("-" * 75)
game = True
while game:
	print()
	human_choice = input("What is your choice (r/p/s)? ").strip().lower()

	while human_choice not in choices_val:
		human_choice = input("Please choose a valid option (r/p/s): ").strip().lower()
		
	def shuffle():
		return random.choice(choices_val)
	comp_choice = shuffle()

	def who_won():
		if comp_choice == human_choice:
			return f"You both chose {choices_map[comp_choice].upper()}.\nIT'S A TIE!"
		elif comp_choice == "r":
			if human_choice == "p":
				return "PAPER defeats ROCK.\nYOU WIN!"
			else:
				return "SCISSORS loses to ROCK.\nYOU LOSE!"
		elif comp_choice == "p":
			if human_choice == "s":
				return "SCISSORS defeats PAPER.\nYOU WIN!"
			else:
				return "ROCK loses to PAPER.\nYOU LOSE!"
		elif comp_choice == "s":
			if human_choice == "r":
				return "ROCK defeats SCISSORS.\nYOU WIN!"
			else:
				return "PAPER loses to SCISSORS.\nYOU LOSE!"

	print(f"You chose: {choices_map[human_choice].upper()} and the computer chose: {choices_map[comp_choice].upper()}")
	print(who_won())
	print()
	
	play_again = input("Want to play again? Type either 'y' for yes or 'n' for no: ").strip().lower()
	while play_again not in binary_choice:
		play_again = input("Please type a valid input. (y/n)? ").strip().lower()

	if play_again == "y":
		print("-" * 75)
	else:
		game = False
		print("\nThanks for playing!")
		print("|" * 75)
