import random
from data import data
from logo import logodesign, vs


# data format
def format_data(a):
    name = a['name']
    desc = a['description']
    country = a['country']
    return f"{name}, a {desc}, from {country}"


# Comparing
def compare(guess, a_follower, b_follower):
    if a_follower > b_follower:
        if guess == 'a':
            return True
        else :
            return False
    else:
        if guess == 'b':
            return True
        else :
            return False



# Start from here
print("Welcome to Game!")
print(logodesign)

# Score = count points
score = 0

# if wwrong answer then game get stopped
game_continue = True

# a get random data from data file (data.py)
a = random.choice(data)

while game_continue:
    b = random.choice(data)
    while a == b:
        b = random.choice(data)

    print(f"Compare A: {format_data(a)}")
    print(vs)
    print(f"Compare B: {format_data(b)}")

    # find followers of a
    a_followers = a['follower_count']
    # find followers of b
    b_followers = b['follower_count']

    # Ask user's choice
    user_ans = input("Who has more followers? Enter your choice ['A','B']: ").lower()

    # if user answer is not valid(a,b) then ask again
    while user_ans not in ['a', 'b']:
        print("⚠ Invalid input! Please enter 'A' or 'B'")
        user_ans = input("Who has more followers? Enter your choice ['A','B']: ").lower()

    # Now compare User answers to actual answer ,if it is correct then score get increase
    # otherwise game ended
    if compare(user_ans, a_followers, b_followers):
        score += 1
        print(f"You got it! Current score: {score}\n")
        a = b
    else:
        print(f"Sorry, wrong answer. Final score: {score}")
        game_continue = False
