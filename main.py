# import colour and fonts from ui.py
from ui import(
    BOARD_COLOUR,
    BACKGROUND_COLOUR,
    TITLE_COLOUR,
    MINI_COLOUR,
    HOVER_SHADE,
    SCORES_PANEL_SHADE,
    FONT_TITLE,
    FONT_MINI,
    FONT_BUTTONS,
)
# import functions from ui.py
from ui import draw_player_panel, scores_panel, draw_board_donuts, draw_hover_donuts
# import game logic info from game_logic.py 
from game_logic import board, donut_into_board, player_win_check, reset_board
# import player info from player.py
from player import Player
# import score functions from save.py
from save import load_scores, save_scores


# declaring constants to be used
SCREEN_SIZE_W = 700
SCREEN_SIZE_H = 650

ROWS = 6
COLUMNS = 7
TILE_SIZE = 40 # size of tile in px
MARGIN = 10

BOARD_WIDTH = COLUMNS * TILE_SIZE + MARGIN * 2
BOARD_HEIGHT = ROWS * TILE_SIZE + MARGIN * 2

# Position = edge's coordinate, width / height = full length
BOARD_POSITION_W = (SCREEN_SIZE_W - BOARD_WIDTH) // 2 # ie left edge (x coordinate of board) on screen, BOARD_POSITION_W = 200
BOARD_POSITION_H = (SCREEN_SIZE_H - BOARD_HEIGHT) // 2 + 90 # ie top edge (y coordinate of board) on screen, BOARD_POSITION_H = 285


# pygame section - https://www.pygame.org/docs/
import pygame 

pygame.init() # initialise pygame and modules 
my_screen = pygame.display.set_mode((SCREEN_SIZE_W, SCREEN_SIZE_H)) # create window (width, height - both in px) 

# button rectangles for positioning + sizing
new_game_rect = pygame.Rect(SCREEN_SIZE_W // 2 - 100, 590, 100, 35) # (left ie x coordinate, top ie y coordinate, width, height) need this step instead of pygame.draw.rect as pygame draw rect stores pixels for rectangle but not ACTUAL position + size. https://www.pygame.org/docs/ref/rect.html
reset_all_rect = pygame.Rect(SCREEN_SIZE_W // 2 + 10, 590, 100, 35)

player1 = Player(1, "Player 1", "vanilla") # Player(id, name, donut_type), making player1's player object
player2 = Player(2, "Player 2", "chocolate") # making player2's player object

players = { # dictionary for mapping 1 -> player1, 2 -> player2, dictionary is used so can access player obj.s using id no. easier.
    1: player1,
    2: player2
}

load_scores(players) # calling save.py function 'load_scores' to load scores from disk into players' player obj.s

# player panel constants 
current_player = 1 # default start with player 1
game_over = False # True = next round won't happen
winner = None # no winner at start

# main game loop
running = True

while running:
    for event in pygame.event.get(): # pygame.event.get() checks all the user's actions with mouse and keyboard and screen https://www.pygame.org/docs/ref/event.html#pygame.event.get
        # if mouse clicks cross, game screen closes
        if event.type == pygame.QUIT: # event.type is checking the type of event that happened, eg was it a mouse click or what; 
                                      # pygame.QUIT is like if the user presses the cross button to exit screen https://www.pygame.org/docs/ref/pygame.html?highlight=quit#pygame.quit
            running = False # so now it quits this 'running' while loop, game window closes
        
        if event.type == pygame.MOUSEBUTTONDOWN: # https://www.pygame.org/docs/ref/mouse.html https://stackoverflow.com/questions/70393064/what-does-event-pos0-mean-in-the-pygame-library-i-saw-an-example-using-it (confused for pos0 but using just event.pos)
            mouse_x, mouse_y = event.pos # mouse x and y coordinates retrieved
            
            # if mouse clicks button 'New Game'
            if new_game_rect.collidepoint(mouse_x, mouse_y): # collidepoint(x, y) -> bool returns True if x, y is in rectangle https://www.pygame.org/docs/ref/rect.html#pygame.Rect.collidepoint
                reset_board(board) # resets board for new game
                game_over = False
                winner = None
                current_player = 1 # sets current player back to 'player 1' for new game to start
                continue 

            # if mouse clicks button 'Reset All'
            if reset_all_rect.collidepoint(mouse_x, mouse_y):
                reset_board(board)
                game_over = False
                winner = None
                current_player = 1 
                players[1].reset_all() # puts 1 into Players class using function def(reset_all) in Players class to reset score to 0
                players[2].reset_all() # puts 2 into Players class using function def(reset_all) in Players class to reset score to 0
                save_scores(players) # calling save.py function 'save_scores' to stores scores (0 for both players) into disk for players' player obj.s
                continue
            
             # if mouse clicks board, calculates which column mouse pressed on, then donut goes into the column unless column is already full
            if not game_over:
                if BOARD_POSITION_W <= mouse_x <= BOARD_POSITION_W + BOARD_WIDTH and BOARD_POSITION_H <= mouse_y <= BOARD_POSITION_H + BOARD_HEIGHT:
                    column = (mouse_x - BOARD_POSITION_W - MARGIN) // TILE_SIZE # (mouse x coordinate - left edge x coordinate of board - margin's 10 inner padding) THEN // tile size to know which column is being clicked
                    if 0 <= column < COLUMNS: # checking if column is valid, ie '0 <= column < 7'
                        success = donut_into_board(board, column, current_player) # calling donut_into_board function from game_logic.py to drop donut into board at the column clicked by user, success = bool (True / False)
                        if success:
                            if player_win_check(board, current_player): # checking if current player has won after dropping donut into board
                                game_over = True # stops next round
                                winner = current_player # stores winner's player id into variable 'winner'
                                players[winner].win() # puts current_player winner 'winner' into Players class using def(win) in Players class
                                save_scores(players) # updates scores onto disk into function save_scores save.py 
                            else:
                                if current_player == 1:
                                    current_player = 2
                                else:
                                    current_player = 1

    my_screen.fill(BACKGROUND_COLOUR) # fills screen with background colour

    # title display https://www.pygame.org/docs/ref/surface.html 
    title = FONT_TITLE.render("Donut Connect 4", True, TITLE_COLOUR) # (text, antialiasing(True/False), colour)
    my_screen.blit(title, (SCREEN_SIZE_W // 2 - title.get_width() // 2, 35)) # source, dest ie destination (35 as space from top)

    # subtitle display
    subtitle = FONT_MINI.render("Connect four to win ~ Winners get upgrades", True, MINI_COLOUR)
    my_screen.blit(subtitle, (SCREEN_SIZE_W // 2 - subtitle.get_width() // 2, 40 + title.get_height()))

    # scores display
    scores_width = 200 # storing scores panel width as 200 px 
    scores_height = 60 # storing scores panel height as 60 px
    x_scores = (SCREEN_SIZE_W - scores_width) // 2 # x coordinate of scores panel 
    y_scores = 110 # y coordinate of scores panel
    scores_panel(my_screen, SCREEN_SIZE_W, x_scores, y_scores, scores_width, scores_height, str(players[1].score), str(players[2].score)) # calling scores_panel function from ui.py to draw scores panel

    # player panel display
    draw_player_panel(my_screen, 170, 180, players[1], current_player == 1) # calling draw_player_panel function from ui.py to draw player panel for player 1
    draw_player_panel(my_screen, 370, 180, players[2], current_player == 2) # calling draw_player_panel function from ui.py to draw player panel for player 2

    # hover donuts display
    if not game_over: 
        draw_hover_donuts(my_screen, BOARD_POSITION_W, BOARD_POSITION_H, current_player, TILE_SIZE, MARGIN) # if game is not over, hover donuts are still shown above board

    # using https://www.pygame.org/docs/ref/draw.html as i've never learnt how to draw using pygame
    # surface, color, rect [x,y,width,height], width=0, border_radius=0, border_top_left_radius=-1, border_top_right_radius=-1, border_bottom_left_radius=-1, border_bottom_right_radius=-1
    # saw example code here to know how to layout my things into () of pygame.draw.rect() -> https://stackoverflow.com/questions/62969831/what-are-the-different-colors-for-pygame-draw-rect-in-python
    pygame.draw.rect(my_screen, BOARD_COLOUR, [BOARD_POSITION_W, BOARD_POSITION_H, BOARD_WIDTH, BOARD_HEIGHT], border_radius=15)

    # make loop to draw circle holes for tiles (process documented in documentation pdf)
    for row in range(ROWS):
        for column in range(COLUMNS):
            x = BOARD_POSITION_W + column * TILE_SIZE + TILE_SIZE // 2 + MARGIN
            y = BOARD_POSITION_H + row * TILE_SIZE + TILE_SIZE // 2 + MARGIN
            pygame.draw.circle(my_screen, BACKGROUND_COLOUR, (x, y), TILE_SIZE // 2 - 6) # examples seen from https://github.com/search?q=pygame.draw.circle+language%3APython&type=Code&l=Python 
        
    draw_board_donuts(board, my_screen, BOARD_POSITION_W, BOARD_POSITION_H, TILE_SIZE, MARGIN) # calling draw_board_donuts function from ui.py to draw donuts on board based on board 2D list

    # display text between the board and buttons
    if game_over:
        switch_text = FONT_MINI.render(f"Player {winner} won!!", True, TITLE_COLOUR) # display 'Player X won!!' if game is over
    else:
        switch_text = FONT_MINI.render(f"Player {current_player}'s turn", True, TITLE_COLOUR) # keep displaying each player's turn until one player wins

    my_screen.blit(switch_text, (SCREEN_SIZE_W // 2 - switch_text.get_width() // 2, 558))

    # draw buttons
    pygame.draw.rect(my_screen, HOVER_SHADE, new_game_rect, border_radius=15) # draw.rect(surface, colour, rect positions + dimensions), new_game_rect stores new game rectangle positions + dimensions
    new_game_button_text = FONT_BUTTONS.render("New Game", True, TITLE_COLOUR)
    my_screen.blit(new_game_button_text, (new_game_rect.centerx - new_game_button_text.get_width() // 2, new_game_rect.centery - new_game_button_text.get_height() // 2))

    pygame.draw.rect(my_screen, SCORES_PANEL_SHADE, reset_all_rect, border_radius=15)
    reset_all_button_text = FONT_BUTTONS.render("Reset All", True, TITLE_COLOUR)
    my_screen.blit(reset_all_button_text, (reset_all_rect.centerx - reset_all_button_text.get_width() // 2, reset_all_rect.centery - reset_all_button_text.get_height() // 2))

    pygame.display.flip() # flips different screens to display 

pygame.quit() # quits pygame modules when while loop is exited