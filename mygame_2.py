import random
import sys
class game:
    r = ["stone","paper","scissor"]
    score_comp = 0
    score_user = 0
    def __init__(self,choice):
        self.choice = choice

    def play(self):
        rnd = random.choice(game.r)
        self.rnd = rnd
        
        if self.rnd == self.choice:
            print(f"both players chooses {self.choice}")
            print(f"match is tie")
            with open("score.txt","a+") as w:
                    
                w.write(f"your's score is {game.score_user}\n")
                w.write(f"computer's score is {game.score_comp}\n\n")
        
        elif((self.rnd=="stone" and self.choice=="paper") or (self.rnd=="paper" and self.choice=="scissor") or (self.rnd=="scissor" and self.choice=="stone")):
            print(f"you wins")
            print(f"you chosen:{self.choice}")
            print(f"computer chosen:{self.rnd}")
            game.score_user +=1
            with open("score.txt","a+") as w:
                   
                w.write(f"your's score is {game.score_user}\n")
                w.write(f"computer's score is {game.score_comp}\n\n")

        elif((self.choice=="stone" and self.rnd=="paper") or (self.choice =="paper" and self.rnd=="scissor") or (self.choice =="scissor" and self.rnd=="stone")):
            print(f"computer wins")
            print(f"you chosen:{self.choice}")
            print(f"computer chosen:{self.rnd}")
            game.score_comp +=1
            with open("score.txt","a+") as w:
                    
                w.write(f"your's score is {game.score_user}\n")
                w.write(f"computer's score is {game.score_comp}\n\n")

    @staticmethod
    def show_score():
        print("-"*20)
        print("score of game:")
        print("-"*20)

        if (game.score_user <game.score_comp):
            print(f"score of computer : {game.score_comp}")
            print(f"score of you : {game.score_user}")
            print(f"computer wins {game.score_comp}/3 rounds")

        elif (game.score_user >game.score_comp):
            print(f"score of you : {game.score_user}")
            print(f"score of computer : {game.score_comp}")
            print(f"you wins {game.score_user}/3 rounds")

        elif (game.score_user == game.score_comp):
            print("no one win the matches")
            print(f"you wins {game.score_user}/3 rounds")
            print(f"computer wins {game.score_comp}/3 rounds")

    @staticmethod
    def history():
        try:
            print("-"*20)
            print("score of previous 3 round are:")
            print("-"*20)
            with open("score.txt","r") as r:
                print(r.read())
        except:
            print("something went wrong.")
            sys.exit()

def main():

    while True:
        print("-"*20)
        print("press 1: play")
        print("press 2: score")
        print("press 3: game history")
        print("press 4: exit")

        print("-"*20)
        option = int(input("enter the option:"))
        match option:
        
            case 1:
                game.score_comp = 0
                game.score_user = 0
                with open("score.txt","w") as p:
                    p.write('\n')
                for i in range(1,4):
                    try:
                        print("-"*20)
                        a = input("enter your choice(stone/paper/scissor):").lower()
                        print("-"*20)
                    except:
                        print("invalid input..!")
                        continue
                    print(f"round {i}")
                    print("-"*7)
                    g = game(a)
                    g.play()
            
            case 2:
                game.show_score()
                
            case 3:
                game.history()

            case 4:
                print("exiting...")      
                sys.exit("-"*int(20))
        
            
        
if __name__ == "__main__":
    main()

