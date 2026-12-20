import random
from data import game_data


def generate_question():
    compare1=random.choice(game_data)
    print(f"Compare 1 :{compare1['name']} a {compare1['description']} from {compare1['country']}")
    compare2 = random.choice(game_data)
    while compare1 == compare2:
        compare2 = random.choice(game_data)
    print(f"Compare2 :{compare2['name']} a {compare2['description']} from {compare2['country']}")    
    return compare1,compare2

score = 0

result1,result2=generate_question()
game_over = True
while  game_over is True:
    choice = int(input("Who has more followers ?Type '1' or '2':"))
    if choice == 1:
        if result1['follower_count'] > result2['follower_count']:
            print("Correct")
            score += 1    
            print(f"Your score is:{score}")
            result1 = result2
            print(f"Compare 1 :{result1['name']} a {result1['description']} from {result1['country']}")
            result2 = random.choice(game_data)
            while result1 == result2:
                result2 = random.choice(game_data)
            print(f"Compare2 :{result2['name']} a {result2['description']} from {result2['country']}")
        elif result1['follower_count'] < result2['follower_count']:   
            print("Wrong") 
            print(f"Final score is :{score}")
            game_over = False
    elif choice == 2:
        if result2['follower_count'] > result1['follower_count']:
            print("Correct") 
            score += 1     
            print(f"Your score is:{score}")
            result1 = result2
            print(f"Compare 1 :{result1['name']} a {result1['description']} from {result1['country']}")
            result2 = random.choice(game_data)
            while result1 == result2:
                result2 = random.choice(game_data)
            print(f"Compare2 :{result2['name']} a {result2['description']} from {result2['country']}")
        elif  result2['follower_count'] < result1['follower_count']:     
            print("Wrong")
            print(f"Final score is :{score}")
            game_over = False
    
    