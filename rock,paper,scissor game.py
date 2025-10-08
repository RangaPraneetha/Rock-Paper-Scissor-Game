import random

print("🎮 Welcome to Rock, Paper, Scissors Game!")
print("Type 'exit' anytime to quit.\n")

while True:
    # Take user input
    user = input("Enter your choice ('rock', 'paper', 'scissor'): ").lower()
    
    # Exit condition
    if user == 'exit':
        print("👋 Thanks for playing! ")
        break

    # Validate input
    if user not in ['rock', 'paper', 'scissor']:
        print("❌ Invalid choice! Please choose 'rock', 'paper', or 'scissor'.\n")
        continue

    # Computer's random choice
    computer = random.choice(['rock', 'paper', 'scissor'])
    print("User's Choice:", user)
    print("Computer's Choice:", computer)

    # Decide the winner
    if user == computer:
        print("😐 It's a Tie!\n")
    elif (user == 'rock' and computer == 'scissor') or \
         (user == 'paper' and computer == 'rock') or \
         (user == 'scissor' and computer == 'paper'):
        print("🎉 You Win!\n")
    else:
        print("💻 Computer Wins!\n")
