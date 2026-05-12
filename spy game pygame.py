import pygame
import random
import sys

# --- 1. SETUP & CONFIGURATION ---
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spy Game (GUI Version)")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (200, 50, 50)
GREEN = (50, 200, 50)
BLUE = (50, 50, 220)

# Fonts
font_large = pygame.font.SysFont("arial", 40, bold=True)
font_med = pygame.font.SysFont("arial", 30)
font_small = pygame.font.SysFont("arial", 20)

# --- 2. YOUR EXACT DATA & VARIABLES ---
# I am using the lists exactly as you wrote them in your file
places = ["school", "hospital", "mosque", "church", "submarine"]
foods = ["koshari", "kabsa", "hawawshi", "om ali", "mahshi"]

# Game Variables
game_state = "SETUP"  # States: SETUP, FINGERPRINT, RESULT, FINISH
players = 3           # Default starting value
spies = 1             # Default starting value
choice = 1            # 1 = Place, 2 = Food
spyList = []
choiceSentence = ""
current_player_idx = 0

# --- 3. HELPER FUNCTIONS ---
def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    rect = img.get_rect(center=(x, y))
    screen.blit(img, rect)

def draw_button(rect, color, text):
    pygame.draw.rect(screen, color, rect)
    pygame.draw.rect(screen, BLACK, rect, 2)
    draw_text(text, font_small, BLACK, rect.centerx, rect.centery)
    return rect

# --- 4. MAIN GAME LOOP ---
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(WHITE)
    events = pygame.event.get()
    
    for event in events:
        if event.type == pygame.QUIT:
            running = False

    # ==========================================
    # STATE 1: SETUP (Replaces your input() calls)
    # ==========================================
    if game_state == "SETUP":
        draw_text("GAME SETUP", font_large, BLACK, WIDTH//2, 50)

        # A. Category Choice
        cat_str = "Place" if choice == 1 else "Food"
        draw_text(f"Category: {cat_str}", font_med, BLACK, WIDTH//2, 150)
        btn_cat = pygame.Rect(WIDTH//2 - 100, 180, 200, 40)
        if draw_button(btn_cat, GRAY, "Switch Category").collidepoint(pygame.mouse.get_pos()):
             if pygame.mouse.get_pressed()[0]:
                 pygame.time.delay(150) # Debounce
                 choice = 2 if choice == 1 else 1

        # B. Players Count
        draw_text(f"Players: {players}", font_med, BLACK, WIDTH//2, 260)
        btn_p_down = draw_button(pygame.Rect(WIDTH//2 - 80, 290, 40, 40), RED, "-")
        btn_p_up = draw_button(pygame.Rect(WIDTH//2 + 40, 290, 40, 40), GREEN, "+")

        # C. Spies Count
        draw_text(f"Spies: {spies}", font_med, BLACK, WIDTH//2, 360)
        btn_s_down = draw_button(pygame.Rect(WIDTH//2 - 80, 390, 40, 40), RED, "-")
        btn_s_up = draw_button(pygame.Rect(WIDTH//2 + 40, 390, 40, 40), GREEN, "+")

        # Handle Clicks for counters
        for event in events:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if btn_p_down.collidepoint(event.pos) and players > 2:
                    players -= 1
                if btn_p_up.collidepoint(event.pos):
                    players += 1
                if btn_s_down.collidepoint(event.pos) and spies > 1:
                    spies -= 1
                if btn_s_up.collidepoint(event.pos) and spies < players:
                    spies += 1
        
        # D. Start Button
        btn_start = pygame.Rect(WIDTH//2 - 100, 500, 200, 60)
        draw_button(btn_start, BLUE, "START GAME")
        
        if pygame.mouse.get_pressed()[0] and btn_start.collidepoint(pygame.mouse.get_pos()):
            # --- YOUR LOGIC INITIALIZATION ---
            spyList = random.sample(range(players), spies)
            if choice == 1:
                choiceSentence = "Place is " + random.choice(places)
            elif choice == 2:
                choiceSentence = "Food is " + random.choice(foods)
            
            current_player_idx = 0
            game_state = "FINGERPRINT"
            pygame.time.delay(200)

    # ==========================================
    # STATE 2: FINGERPRINT (Replaces "Player X: use your fingerprint")
    # ==========================================
    elif game_state == "FINGERPRINT":
        draw_text(f"Player {current_player_idx + 1}", font_large, BLACK, WIDTH//2, 100)
        draw_text("Pass device to this player", font_med, BLACK, WIDTH//2, 150)

        # Draw a visual fingerprint sensor
        sensor_rect = pygame.Rect(WIDTH//2 - 60, HEIGHT//2 - 80, 120, 160)
        pygame.draw.ellipse(screen, GRAY, sensor_rect)
        pygame.draw.ellipse(screen, BLACK, sensor_rect, 2)
        draw_text("TOUCH", font_small, BLACK, WIDTH//2, HEIGHT//2)
        
        draw_text("Click the sensor to reveal", font_small, BLACK, WIDTH//2, HEIGHT//2 + 100)

        if pygame.mouse.get_pressed()[0] and sensor_rect.collidepoint(pygame.mouse.get_pos()):
            game_state = "RESULT"
            pygame.time.delay(200)

    # ==========================================
    # STATE 3: RESULT (Replaces the if/else logic)
    # ==========================================
    elif game_state == "RESULT":
        # Check if current player is in spyList (Your Logic)
        if current_player_idx in spyList:
            draw_text("You are SPY XD", font_large, RED, WIDTH//2, HEIGHT//2 - 50)
            # Spies don't see the location!
        else:
            draw_text("You are not SPY :)", font_large, GREEN, WIDTH//2, HEIGHT//2 - 50)
            draw_text(choiceSentence, font_large, BLACK, WIDTH//2, HEIGHT//2 + 20)

        # The "Ok?" button
        btn_ok = pygame.Rect(WIDTH//2 - 80, 500, 160, 50)
        draw_button(btn_ok, BLUE, "OK? (Hide)")

        if pygame.mouse.get_pressed()[0] and btn_ok.collidepoint(pygame.mouse.get_pos()):
            # Logic for next player
            current_player_idx += 1
            if current_player_idx < players:
                game_state = "FINGERPRINT" # Loops back for next player
            else:
                game_state = "FINISH"
            pygame.time.delay(200)

    # ==========================================
    # STATE 4: FINISH (Replaces "FIND OUT THE SPY")
    # ==========================================
    elif game_state == "FINISH":
        screen.fill((50, 0, 0)) # Dark red background for drama
        draw_text("###################", font_med, WHITE, WIDTH//2, 100)
        draw_text("FIND OUT THE SPY ^_^!!!", font_large, WHITE, WIDTH//2, HEIGHT//2)
        draw_text("###################", font_med, WHITE, WIDTH//2, HEIGHT - 100)
        
        btn_restart = pygame.Rect(WIDTH//2 - 100, 500, 200, 50)
        draw_button(btn_restart, WHITE, "Play Again")
        
        if pygame.mouse.get_pressed()[0] and btn_restart.collidepoint(pygame.mouse.get_pos()):
            game_state = "SETUP"

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()