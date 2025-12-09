import data
import art
import random

def check_same(a, b):
    while a == b:
        b = data.data[random.randint(0, len(data.data)-1)]
    return b
    
def compare_followers(a_followers, b_followers):
    followers_a = a_followers['follower_count']
    followers_b = b_followers['follower_count']
    if followers_a > followers_b:
        return 'a'
    else:
        return 'b'
    
def main():
    print(art.logo)
    score = 0
    a_follower = data.data[random.randint(0, len(data.data)-1)]
    b_follower = data.data[random.randint(0, len(data.data)-1)]
    game_should_continue = True

    while game_should_continue:
        print(f"Compare A: {a_follower['name']}, a {a_follower['description']}, from {a_follower['country']}.")
        print(art.vs)
        print(f"Against B: {b_follower['name']}, a {b_follower['description']}, from {b_follower['country']}.")

        user_choice = input("Who has more followers? Type 'A' or 'B': ").lower()
        correct_answer = compare_followers(a_follower, b_follower)

        if user_choice == correct_answer:
            score += 1
            print(f"You're right! Current score: {score}.")
            a_follower = b_follower
            b_follower = data.data[random.randint(0, len(data.data)-1)]
            b_follower = check_same(a_follower, b_follower)
        else:
            game_should_continue = False
            print(f"Sorry, that's wrong. Final score: {score}")

main()