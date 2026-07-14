import pygame

pygame.init()



# VISUAL CONSTANTS

# Screen's main colours
BOARD_COLOUR = (237, 196, 203)
BACKGROUND_COLOUR = "#FAF4F5"

# Font colours
TITLE_COLOUR = "#4F2F34"
BODY_COLOUR = "#4F2F34"
MINI_COLOUR = "#A2737B"
MINI23_COLOUR = "#A2737B"
SCORES_NO_COLOUR = "#C46C7B"

# Shape shades
HOVER_SHADE = "#F5ECEE"
SCORES_PANEL_SHADE = "#FEFBFC"

# Size of donut token
DONUT_SIZE = 60



# FONTS https://www.pygame.org/docs/ref/font.html 

FONT_TITLE = pygame.font.Font('fonts/Georgia_Bold_Italic.ttf', 32) # https://www.youtube.com/watch?v=tK-r89FYF-M
FONT_BODY = pygame.font.Font('fonts/Georgia_Bold_Italic.ttf', 18)
FONT_MINI = pygame.font.Font('fonts/georgia.ttf', 16)
FONT_MINI2 = pygame.font.Font('fonts/georgia.ttf', 11)
FONT_MINIEST = pygame.font.Font('fonts/georgia.ttf', 10)
FONT_GEORGIAB = pygame.font.Font('fonts/georgiab.ttf', 20)
FONT_BUTTONS = pygame.font.Font('fonts/georgiab.ttf', 14)



# IMAGES

vanilla_donut_raw_image = pygame.image.load('images/vanilla_donut.png') # https://www.pygame.org/docs/ref/image.html
chocolate_donut_raw_image = pygame.image.load('images/chocolate_donut.png')
vanilla_donut_image = pygame.transform.smoothscale(vanilla_donut_raw_image, (DONUT_SIZE, DONUT_SIZE)) # (surface, size (coordinates)) https://www.pygame.org/docs/ref/transform.html
chocolate_donut_image = pygame.transform.smoothscale(chocolate_donut_raw_image, (DONUT_SIZE, DONUT_SIZE))



# FUNCTIONS

# section for donut size to fit tile 
def fit_donut_to_tile(image_raw, tile_size):
    padding = 6
    size = tile_size - padding * 2 # making sure donut size is smaller than 40 px so there's space for padding on left and right sides of tile 
    return pygame.transform.smoothscale(image_raw, (size, size))


# section for player panel
def draw_player_panel(screen, x, y, player_obj, turn):
    background = HOVER_SHADE if turn else BACKGROUND_COLOUR # so when it's player 1 / player 2's turn then it shows a hover shade rectangle shape on top of "Player X"

    pygame.draw.rect(screen, background, [x, y, 170, 52], border_radius=28)

    if player_obj.player_donut == "vanilla":
        donut_image = vanilla_donut_image
    else:
        donut_image = chocolate_donut_image

    donut_rectangle = donut_image.get_rect(center = (x + 40, y + 28)) # https://stackoverflow.com/questions/42577197/pygame-how-to-correctly-use-get-rect
    screen.blit(donut_image, donut_rectangle) # .blit(source, dest)

    player_label = FONT_BODY.render(player_obj.player_name, True, BODY_COLOUR)
    screen.blit(player_label, (x + 70, y + 15)) # tested coordinates manually to find correct x and y points


# section for scores panel
def scores_panel(screen, screen_width, x, y, width, height, streak_1, streak_2):
    pygame.draw.rect(screen, SCORES_PANEL_SHADE, [x, y, width, height], border_radius=15)

    scores_text = FONT_MINIEST.render("SCORE", True, MINI23_COLOUR)
    screen.blit(scores_text, (screen_width // 2 - scores_text.get_width() // 2, 148))

    scores_player1_text = FONT_MINI2.render("Player 1", True, MINI_COLOUR)
    player1_x = screen_width // 2 - scores_player1_text.get_width() // 2 - 60
    screen.blit(scores_player1_text, (player1_x, 120))

    scores_player2_text = FONT_MINI2.render("Player 2", True, MINI_COLOUR)
    player2_x = screen_width // 2 - scores_player2_text.get_width() // 2 + 60
    screen.blit(scores_player2_text, (player2_x, 120))

    colon_text = FONT_BUTTONS.render(":", True, TITLE_COLOUR)
    screen.blit(colon_text, (screen_width // 2 - colon_text.get_width() // 2, 128))

    player1_scores = FONT_GEORGIAB.render(streak_1, True, SCORES_NO_COLOUR)
    screen.blit(player1_scores, (player1_x + scores_player1_text.get_width() // 2 - player1_scores.get_width() // 2, 135))

    player2_scores = FONT_GEORGIAB.render(streak_2, True, SCORES_NO_COLOUR)
    screen.blit(player2_scores, (player2_x + scores_player2_text.get_width() // 2 - player2_scores.get_width() // 2, 135))


# section for board donuts
def draw_board_donuts(board, screen, board_x, board_y, tile_size, margin):
    # nested loop for checking each position of board
    for row in range(len(board)): # len(board) = 6, ie 6 rows
        for column in range(len(board[0])): # len(board[0]) = 7, ie 0 position of board is [0, 0, 0, 0, 0, 0, 0] of board, ie first row with 7 items inside. so in range len(board[0]) = in range(7)
            value = board[row][column]
            if value == 0:
                continue 
            elif value == 1:
                donut_image = fit_donut_to_tile(vanilla_donut_raw_image, tile_size)
            elif value == 2:
                donut_image = fit_donut_to_tile(chocolate_donut_raw_image, tile_size)

            x = board_x + margin + column * tile_size + tile_size // 2 # x coordinate of 'rect'
            y = board_y + margin + row * tile_size + tile_size // 2 # y coordinate of 'rect'

            rect = donut_image.get_rect(center=(x,y))
            screen.blit(donut_image, rect)


# section for hover donuts
def draw_hover_donuts(screen, board_x, board_y, current_player, tile_size, margin):
    if current_player == 1:
        base_image = vanilla_donut_raw_image
    elif current_player == 2:
        base_image = chocolate_donut_raw_image
    
    hover_donut = fit_donut_to_tile(base_image, tile_size) 
    hover_donut.set_alpha(150) # 0 = fully invisible 255 = fully have colour https://www.pygame.org/docs/ref/surface.html#pygame.Surface.set_alpha

    y = board_y - tile_size // 2 # y coordinate of 'rect'

    for column in range(7): # only x coordinate changes for hover donuts, so looping through 7 columns & y coordinate does not need to change, ie does not need a for loop
        x = board_x + margin + column * tile_size + tile_size // 2 # x coordinate of 'rect'
        rect = hover_donut.get_rect(center=(x, y))
        screen.blit(hover_donut, rect)