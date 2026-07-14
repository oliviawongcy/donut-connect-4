import json # https://docs.python.org/3/library/json.html # converts python dict -> json (using json.dump) & converts json -> python dict (using json.load)
# str used as json keys must be strings

FILE = "data/scores.json"

def load_scores(players): # reads 'loads' scores from disk
    try:
        with open(FILE, "r") as f: # f = open FILE ("data/scores.json") in read mode and read it and automatically closes file
        # f = file object (eg used for f.read() / f.close() in code below. -> using with open( , ) as : syntax instead of manually 
            
            data = json.load(f) # reads json from file FILE and converts into a python dictionary 
            
            for player_id, score in data.items(): # "for each saved player id and score:" data.items loops through each id & their score
                players[int(player_id)].score = score # store new saved score (loaded from the file) replacing old score that used to be stored in its player object
                # players[int(player_id)] = the whole player object eg player 1 or player 2 
                # players[int(player_id)].score = the score stored in the player object 
                # .score eplanation: p.score = 3 means go to player object p and change its score to 3
                # 'score' on the right of = is new score from the file
    
    except FileNotFoundError: # if file doesn't exist it runs, eg when first time of game / scores.json not created yet
        pass # "do nothing" - scores stay at 0 ie won't crash even if scores json file not found yet


def save_scores(players): # stores scores into disk 

    data = {str(player_id): p.score for player_id, p in players.items()} # "for player_id, p in players.items()" take player id and its score and store them tgt in NEW dictionary "data"  # eg {"1" : 3, "2" : 2} -> "1": player 1, 3: score of player 1
    # players.items = (1, player 1) (2, player 2), p: player object 
    
    with open(FILE, "w") as f: # w deletes everything inside file and writes new content into it (updated scores)
        json.dump(data, f) # new updated python dictionary -> json and saved to scores.json

