import pygame
import random

# Configurações Iniciais
pygame.init()
LARGURA, ALTURA = 600, 400
TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Logic Match: Eletrônica Digital")

# Cores (Paleta Alegre)
COR_FUNDO = (240, 248, 255) # Alice Blue
COR_CARTA = (100, 149, 237) # Cornflower Blue
COR_TEXTO = (255, 255, 255)
COR_ACERTO = (50, 205, 50)  # Lime Green

fonte = pygame.font.SysFont("Arial", 20, bold=True)

# Definição dos Pares (Porta e sua característica)
itens = [
    ("AND", "A·B = 1 só se 1,1"), ("AND", "A·B = 1 só se 1,1"),
    ("OR", "A+B = 1 se tem 1"), ("OR", "A+B = 1 se tem 1"),
    ("XOR", "Difere: 1 / Igual: 0"), ("XOR", "Difere: 1 / Igual: 0"),
    ("NOT", "Inverte 0->1"), ("NOT", "Inverte 0->1")
]
random.shuffle(itens)

# Estrutura das Cartas
cartas = []
for i in range(8):
    rect = pygame.Rect((i % 4) * 140 + 30, (i // 4) * 150 + 50, 120, 130)
    cartas.append({"rect": rect, "conteudo": itens[i][1], "id": itens[i][0], "revelada": False, "concluida": False})

selecionadas = []
tentativas = 0

running = True
while running:
    TELA.fill(COR_FUNDO)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN and len(selecionadas) < 2:
            mouse_pos = event.pos
            for i, carta in enumerate(cartas):
                if carta["rect"].collidepoint(mouse_pos) and not carta["revelada"]:
                    carta["revelada"] = True
                    selecionadas.append(i)
                    
    # Lógica de Verificação de Pares
    if len(selecionadas) == 2:
        pygame.display.flip()
        pygame.time.delay(800) # Pequena pausa para o jogador ver as cartas
        i1, i2 = selecionadas
        if cartas[i1]["id"] == cartas[i2]["id"]:
            cartas[i1]["concluida"] = True
            cartas[i2]["concluida"] = True
        else:
            cartas[i1]["revelada"] = False
            cartas[i2]["revelada"] = False
        selecionadas = []
        tentativas += 1

    # Desenhar Cartas
    for carta in cartas:
        cor = COR_CARTA
        if carta["concluida"]:
            cor = COR_ACERTO
        
        pygame.draw.rect(TELA, cor, carta["rect"], border_radius=10)
        
        if carta["revelada"] or carta["concluida"]:
            texto = fonte.render(carta["conteudo"], True, COR_TEXTO)
            text_rect = texto.get_rect(center=carta["rect"].center)
            TELA.blit(texto, text_rect)
        else:
            # Verso da carta (ícone de dúvida ou ID de eletrônica)
            duvida = fonte.render("?", True, COR_TEXTO)
            TELA.blit(duvida, duvida.get_rect(center=carta["rect"].center))

    pygame.display.flip()

pygame.quit()
