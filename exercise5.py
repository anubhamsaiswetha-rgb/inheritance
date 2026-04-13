class sport:
    def start(self):
        print("start the game")
class Football(sport):
    def kick(self):
        print("Kick the ball")
class Cricket(sport):
    def bat(self):
        print("strike with a bat")
f=Football()
c=Cricket()
f.start()
f.kick()
c.start()
c.bat()  