import random
score=0

def roller():
      return random.randrange(1,6)
# def roller():
#     return random.seed()

def roll_two_d6():
    num=roller()
    return num

def the_score(score):
    score+=roll_two_d6()
    score+=roll_two_d6()
    return score

# print(the_score(score))
def is_bust(score:int):
    return score>100
# print(is_bust()) #false
# print(score)
      



          
    