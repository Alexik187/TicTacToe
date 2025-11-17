import pygame

BLACK = [0, 0, 0]
RED = [255, 0, 0]
GREEN = [0, 255, 0]
BLUE = [0, 0, 255]
WHITE = [255, 255, 255]

EDGE = 100
MIDDLE = [500, 500]
TILE_LOCATIONS = []

EMPTY = 0
PLAYER_1 = 1
PLAYER_2 = 2

moves = []
player = 1

pygame.init()
screen = pygame.display.set_mode((1000, 1000))
fps = pygame.time.Clock()
title_font = pygame.font.Font(None, 50)
font = pygame.font.Font(None, 50)

def text_input_dialog(prompt):

    text = []
    blink_interval = 500
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if text != []:
                        return "".join(text) 
                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]
                elif event.unicode.isdigit():
                    text.append(event.unicode)

        screen.fill(BLACK)
        title = title_font.render(prompt, True, WHITE)
        screen.blit(title, (MIDDLE[0] - 150, MIDDLE[1] - 60))
        pygame.draw.rect(screen, WHITE, (MIDDLE[0] - 150, MIDDLE[1] - 25, 300, 50), 3)
        input_str = "".join(text)
        screen_text = font.render(input_str, True, WHITE)
        screen.blit(screen_text, (MIDDLE[0] - 145, MIDDLE[1] - 15))

        cursor_on = (pygame.time.get_ticks() // blink_interval) % 2 == 0
        if cursor_on:
            text_w = font.size(input_str)[0]
            cursor_x = (MIDDLE[0] - 145) + text_w
            pygame.draw.line(screen, GREEN, (cursor_x, 480), (cursor_x, 520), 2)

        pygame.display.flip()
        fps.tick(30)

ans = int(text_input_dialog("TILES IN A ROW:"))
if ans > 8:
    ans = int(text_input_dialog("TILES IN A ROW (MAX 8):"))
    
TILE_SIZE = (1000 - 2 * EDGE) / ans

board = [[EMPTY for x in range(ans)] for y in range(ans)]

for y in range(0 , ans):
    for x in range(0 , ans):
        pos = [EDGE + (x * TILE_SIZE) + TILE_SIZE / 2, y * (TILE_SIZE) + EDGE + TILE_SIZE / 2]
        TILE_LOCATIONS.append(pos)

def draw_cross(tile_pos, color):
    pygame.draw.line(screen, color, (tile_pos[0] - ((TILE_SIZE / 2) - 30), tile_pos[1] - ((TILE_SIZE / 2) - 30)), (tile_pos[0] + ((TILE_SIZE / 2) - 30), tile_pos[1] + ((TILE_SIZE / 2) - 30)), 15)
    pygame.draw.line(screen, color, (tile_pos[0] + ((TILE_SIZE / 2) - 30), tile_pos[1] - ((TILE_SIZE / 2) - 30)), (tile_pos[0] - ((TILE_SIZE / 2) - 30), tile_pos[1] + ((TILE_SIZE / 2) - 30)), 15)

def draw_circle(tile_pos, color):
    pygame.draw.circle(screen, color, (int(tile_pos[0]), int(tile_pos[1])), ((TILE_SIZE / 2) - 30), 15)
                     
def draw_board():
    screen.fill(BLACK)
    for i in range(1, int(ans)):
        pygame.draw.line(screen, WHITE, (EDGE, i * TILE_SIZE + EDGE), (1000 - EDGE, i * TILE_SIZE + EDGE), 2)
        pygame.draw.line(screen, WHITE, (i * TILE_SIZE + EDGE, EDGE), (i * TILE_SIZE + EDGE, 1000 - EDGE), 2)
    for r in range(ans):
        for c in range(ans):
            if board[r][c] != EMPTY:
                x = EDGE + (c * TILE_SIZE) + (TILE_SIZE / 2)
                y = EDGE + (r * TILE_SIZE) + (TILE_SIZE / 2)
                if board[r][c] == PLAYER_1:
                    draw_circle([x, y], BLUE)
                elif board[r][c] == PLAYER_2:
                    draw_cross([x, y], RED)
                    
def get_click(mouse_pos):
    global player, board

    if mouse_pos[0] < EDGE or mouse_pos[0] > 1000 - EDGE or mouse_pos[1] < EDGE or mouse_pos[1] > 1000 - EDGE:
        return 0

    col = int((mouse_pos[0] - EDGE) // TILE_SIZE)
    row = int((mouse_pos[1] - EDGE) // TILE_SIZE)

    if board[row][col] == 0:
        board[row][col] = player
        if player == 1:
            player = 2
        else:
            player = 1
        
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos
            get_click(pos)
    
    draw_board()
    pygame.display.flip()
    fps.tick(30)