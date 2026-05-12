import pygame
import sys

# ==========================================
# 1. YOUR ORIGINAL LOGIC (Untouched)
# ==========================================

def check_winner(board, player):
    # check rows
    for row in board:
        if all(cell == player for cell in row):
            return True
    # check columns 
    for col in range(3):
        if all(board[row][col]==player for row in range(3) ):
            return True

    # check diagonals
    if board[0][0] == board[1][1] == board[2][2] == player:
        return True
    if board[0][2] == board[1][1] == board[2][0] == player:
        return True
    return False

board = [[" ", " ", " "] for _ in range(3)]
players = ['X', 'O']
turn = 0

# ==========================================
# 2. PYGAME SETUP
# ==========================================

pygame.init()

WIDTH, HEIGHT = 600, 600
SQUARE_SIZE = WIDTH // 3
LINE_WIDTH = 15

# Colors
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
CIRCLE_COLOR = (239, 231, 200)
CROSS_COLOR = (66, 66, 66)
TEXT_BG_COLOR = (0, 0, 0) # Black background for text readability

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TIC TAC TOE')
screen.fill(BG_COLOR)

# Font for the "Winner" message
font = pygame.font.SysFont('Arial', 80, bold=True)

def draw_lines():
    # Horizontal
    pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)
    # Vertical
    pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), LINE_WIDTH)
    pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

def draw_figures():
    for row in range(3):
        for col in range(3):
            if board[row][col] == 'O':
                pygame.draw.circle(screen, CIRCLE_COLOR, 
                                   (int(col * SQUARE_SIZE + SQUARE_SIZE // 2), int(row * SQUARE_SIZE + SQUARE_SIZE // 2)), 
                                   60, LINE_WIDTH)
            elif board[row][col] == 'X':
                space = 55
                # Ascending line
                pygame.draw.line(screen, CROSS_COLOR, 
                                 (col * SQUARE_SIZE + space, row * SQUARE_SIZE + SQUARE_SIZE - space), 
                                 (col * SQUARE_SIZE + SQUARE_SIZE - space, row * SQUARE_SIZE + space), 25)
                # Descending line
                pygame.draw.line(screen, CROSS_COLOR, 
                                 (col * SQUARE_SIZE + space, row * SQUARE_SIZE + space), 
                                 (col * SQUARE_SIZE + SQUARE_SIZE - space, row * SQUARE_SIZE + SQUARE_SIZE - space), 25)

def display_end_message(message):
    # 1. Draw a background box so text is readable
    text_surface = font.render(message, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
    
    # Draw a black rectangle behind the text
    pygame.draw.rect(screen, TEXT_BG_COLOR, (text_rect.x - 20, text_rect.y - 20, text_rect.width + 40, text_rect.height + 40))
    screen.blit(text_surface, text_rect)
    
    # 2. Update screen so user sees the message
    pygame.display.update()
    
    # 3. Wait 3 seconds, then close
    pygame.time.delay(3000)
    pygame.quit()
    sys.exit()

draw_lines()

# ==========================================
# 3. MAIN LOOP
# ==========================================

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouseX = event.pos[0]
            mouseY = event.pos[1]

            clicked_row = int(mouseY // SQUARE_SIZE)
            clicked_col = int(mouseX // SQUARE_SIZE)

            # Check if cell is empty
            if board[clicked_row][clicked_col] == " ":
                player = players[turn]
                
                # Update board
                board[clicked_row][clicked_col] = player
                
                # Draw the new move immediately
                draw_figures()
                pygame.display.update()

                # CHECK WINNER
                if check_winner(board, player):
                    display_end_message(f"Player {player} Wins!")
                
                # CHECK DRAW
                if all(board[r][c] != " " for r in range(3) for c in range(3)):
                    display_end_message("DRAW!")

                # Switch Turn
                turn = (turn + 1) % 2

    pygame.display.update()