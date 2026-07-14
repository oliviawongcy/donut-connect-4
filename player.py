class Player:
    def __init__(self, player_id, player_name, player_donut):
        self.player_id = player_id
        self.player_name = player_name
        self.player_donut = player_donut 
        self.score = 0 

    # when player wins, it's score increments by 1
    def win(self):
        self.score += 1

    # when 'Reset All' button is pressed, both players' scores = 0
    def reset_all(self):
        self.score = 0

