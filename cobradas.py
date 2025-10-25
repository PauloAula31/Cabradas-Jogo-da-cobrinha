# snake.py
# Jogo da Cobrinha (Snake) usando Pygame
# Controles: setas do teclado (ou WASD)
import pygame
import random
import sys

# Iniciar
pygame.init() # Inicia o game
pygame.display.set_caption("Cobradas | Jogo da Cobrinha") # Define o título da janela

# Configuracoes
BLOCK_SIZE = 20          # tamanho de cada celula (pixels)
GRID_W = 30             # número de celulas horizontal
GRID_H = 20             # número de celulas vertical
WIDTH = BLOCK_SIZE * GRID_W
HEIGHT = BLOCK_SIZE * GRID_H
FPS = 10                # velocidade do jogo

# Cores (RGB)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
RED = (200, 0, 0)
GRAY = (40, 40, 40)

# Tela e relogio
screen = pygame.display.set_mode((WIDTH, HEIGHT)) # cria a janela do jogo
clock = pygame.time.Clock() # controla a velocidade do jogo (FPS)
font = pygame.font.SysFont(None, 28) # desenhas texto na tela # pontuação

def draw_rect_grid(): # criar grades para deixar mais intuitivo 
    for x in range(0, WIDTH, BLOCK_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, BLOCK_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))

def draw_text(text, pos, color=WHITE): # Escrever na tela
    img = font.render(text, True, color) # cria uma imagem com o texto
    screen.blit(img, pos) # desenha o texto na posição desejada (pos)

def random_food_position(snake):
    while True: #garante que a comida não apareça dentro da cobra
        pos = (random.randint(0, GRID_W - 1), random.randint(0, GRID_H - 1)) 
        if pos not in snake:
            return pos

def main():
    # Estado inicial da cobra (lista de tuplas (x, y) em coordenadas de célula)
    cobradas = [(GRID_W // 2, GRID_H // 2), # lista com as posições da cobra (cada item é um bloco)
             (GRID_W // 2 - 1, GRID_H // 2),
             (GRID_W // 2 - 2, GRID_H // 2)]
    direction = (1, 0)  # indo para a direita inicialmente (dx, dy)
    next_direction = direction # guarda a próxima direção

    food = random_food_position(cobradas) # posição da commida aleatoria
    score = 0 # pontuação
    game_over = False # controla se o jogo acaba

    while True:
        # Tratar os eventos do teclado
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN: # Captura das teclas
                if event.key in (pygame.K_UP, pygame.K_w):
                    nd = (0, -1)
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    nd = (0, 1)
                elif event.key in (pygame.K_LEFT, pygame.K_a):
                    nd = (-1, 0)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    nd = (1, 0)
                elif event.key == pygame.K_r and game_over:
                    # Reiniciar
                    main()
                    return
                else:
                    nd = None

                # evita virar 180 graus (colidir consigo mesmo instantaneamente)
                if nd:
                    if (nd[0] * -1, nd[1] * -1) != direction:
                        next_direction = nd

        if not game_over:
            direction = next_direction
            # mover a cobradas: nova cabeça + remover última cauda (a menos que coma)
            head_x, head_y = cobradas[0]
            dx, dy = direction
            new_head = (head_x + dx, head_y + dy)

            # colisões com paredes -> game over
            if (new_head[0] < 0 or new_head[0] >= GRID_W or
                new_head[1] < 0 or new_head[1] >= GRID_H):
                game_over = True

            # colisão com si mesma -> game over
            if new_head in cobradas:
                game_over = True

            cobradas.insert(0, new_head)

            # se comeu a comida
            if new_head == food:
                score += 1
                food = random_food_position(cobradas)
                # opcional: acelerar levemente a cada comida
                # global FPS
                # FPS += 0.5
            else:
                cobradas.pop()  # remove a cauda

        # --- Desenho
        screen.fill(BLACK)
        draw_rect_grid()

        # desenhar comida
        fx, fy = food
        pygame.draw.rect(screen, RED, (fx * BLOCK_SIZE, fy * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))

        # desenhar cobra
        for i, (x, y) in enumerate(cobradas):
            rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            # cabeça com cor diferente
            if i == 0:
                pygame.draw.rect(screen, GREEN, rect)
                # borda para a cabeça
                pygame.draw.rect(screen, DARK_GREEN, rect, 2)
            else:
                pygame.draw.rect(screen, DARK_GREEN, rect)

        # HUD: score
        draw_text(f"Pontos: {score}", (10, 10))

        if game_over:
            # mensagem de game over
            s = "GAME OVER! Pressione R para reiniciar ou feche a janela."
            text_img = font.render(s, True, WHITE)
            rect = text_img.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(text_img, rect)
            draw_text(f"Pontos finais: {score}", (WIDTH // 2 - 70, HEIGHT // 2 + 30))

        pygame.display.flip()
        clock.tick(FPS)

if __name__ == "__main__":
    main()
