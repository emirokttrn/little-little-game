class game:
    def __init__(self,name):
        self.name = name
    def show_info(self):
        print(f"gamename: {self.name}")
class gamecharacter(game):
    def __init__(self,name,moves):
        super().__init__(name)
        self.health=100
        self.mana=50
        self.level=1
        self.xp=0
        self.high_damage=10
        self.low_damage=5
        self.position=[0,0]
        self.moves=moves

    def do_move(self, move):
            if move=='D':
                self.position[0]+=1
                self.mana+=5
                self.xp+=1
                if self.xp==10:
                    self.level+=1
                    self.xp=0
                    self.health+=10
                    return True
            elif move=='A':
                self.position[0]-=1
                self.mana-=self.low_damage
                self.health-=self.high_damage
                if self.health<0 or self.mana<0:
                    return False
            elif move=='S':
                self.position[1]-=1
                self.mana-=self.low_damage
                self.health-=self.low_damage
                if self.health<0 or self.mana<0:
                    return False
            elif move=='W':
                self.position[1]+=1
                self.mana+=5
                self.xp+=1
                if self.xp==10:
                    self.xp=0
                    self.level+=1
                    self.mana+=5
                    return True

    def show_info(self):
        return (
            f"name {self.name}\n"
            f"health: {self.health}\n"
            f"mana: {self.mana}\n"
            f"level: {self.level}\n"
            f"xp: {self.xp}\n"
            f"start_position: {self.position}\n"

        )
game1=gamecharacter(" ", [])
while True:
    move=input("W , A, S , D ").upper()
    if move not in ["W", "A", "S", "D"]:
        print("Invalid move")
        continue
    alive = game1.do_move(move)
    print(game1.show_info())

    if not alive:
        break


















