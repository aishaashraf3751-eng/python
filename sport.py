class sport:
    def __init__(self, player, score):
        self.player = player
        self.score = 0
        self.set_score(score)

    def get_score(self):
        return self.__score

    def set_score(self,new_score):
        valid = type(new_score) is int and new_score >= 0
        if valid:
            self.__score = new_score
        else:
            print(f"rejectes {new_score}: a score is a whole number , 0 or more:")
        return valid

    def info(self):
        print(f"{self.player}: {self.get_score()} points")

    def play(self):
        print(f"{self.player}plays.")

class baseball(sport):
    def info(self):
        print(f"baseball - {self.player}: {self.get_score()} runs")

    def play(self):
        print(f"{self.player} hits a home run")

class football(sport):
    def info(self):
            print(f"baseball - {self.player}: {self.get_score()} goals")

    def play(self):
            print(f"{self.player} scores a goal")

class basketball(sport):
    def info(self):
                 print(f"baseball - {self.player}: {self.get_score()} points")

    def play(self):
                print(f"{self.player} shoots and scores a layup")     

player = input("basball player name?") 
runs = int(input("baseball runs?"))
scoreboard = [baseball(player,runs), football("Marco", 2), basketball("Nina",12)]
for sport in scoreboard:
    sport.info
    sport.play
baseball, football = scoreboard[0], scoreboard[1]

baseball.__score = 999
print("after baseball.__score = 999, get_score() gives", baseball.get_score())
print("attributes really stored:", sorted(vars(baseball)))
for value in [100, -5, "abc"]:
    baseball.set_score(value)

print("final:", baseball.get_score(), "runs and", football.get_score(),"goals")

# sport("Nobody", -3).info()

                
     