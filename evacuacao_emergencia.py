import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
import random
from collections import deque

ESPACO_LIVRE = 0
PAREDE = 1
ASSENTO = 2
PESSOA = 3
SAIDA = 4

LARGURA = 60
ALTURA = 45
PROB_PANICO = 0.08     
ITERACOES_MAX = 300
QTD_PESSOAS = 1000      

grade = np.full((ALTURA, LARGURA), ESPACO_LIVRE, dtype=int)

grade[0, :] = PAREDE
grade[-1, :] = PAREDE
grade[:, 0] = PAREDE
grade[:, -1] = PAREDE

SAIDAS_COORD = [(ALTURA - 1, LARGURA // 2), (ALTURA - 1, LARGURA // 2 + 1), (ALTURA - 1, LARGURA // 2 - 1)]
for sx, sy in SAIDAS_COORD:
    grade[sx, sy] = SAIDA

for i in range(5, ALTURA - 10, 3):  
    for j in range(4, LARGURA - 4):
        if j != LARGURA // 2 and j != LARGURA // 2 - 1 and j != LARGURA // 2 + 1 and j != 12 and j != LARGURA - 13:
            grade[i, j] = ASSENTO
            grade[i+1, j] = ASSENTO  

pessoas = []
while len(pessoas) < QTD_PESSOAS:
    x = random.randint(1, ALTURA - 2)
    y = random.randint(1, LARGURA - 2)
    if grade[x, y] == ESPACO_LIVRE:
        grade[x, y] = PESSOA
        pessoas.append([x, y])

matriz_distancias = np.full((ALTURA, LARGURA), 9999.0)
fila = deque()

for sx, sy in SAIDAS_COORD:
    matriz_distancias[sx, sy] = 0
    fila.append((sx, sy))

while fila:
    cx, cy = fila.popleft()
    dist_atual = matriz_distancias[cx, cy]
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < ALTURA and 0 <= ny < LARGURA:
                if grade[nx, ny] == PAREDE:
                    continue
                custo = 1.41 if (dx != 0 and dy != 0) else 1.0
                if grade[nx, ny] == ASSENTO:
                    custo += 2.0 
                if dist_atual + custo < matriz_distancias[nx, ny]:
                    matriz_distancias[nx, ny] = dist_atual + custo
                    fila.append((nx, ny))

historico_evacuados = []
total_inicial = len(pessoas)

def atualizar(frame):
    global grade, pessoas
    
    if len(pessoas) == 0:
        historico_evacuados.append(total_inicial)
        return [imagem]
    
    random.shuffle(pessoas)
    nova_grade = grade.copy()
    
    for px, py in pessoas:
        if nova_grade[px, py] == PESSOA:
            nova_grade[px, py] = ESPACO_LIVRE
            
    pessoas_restantes = []
    
    for px, py in pessoas:
        if random.random() < PROB_PANICO:
            nova_grade[px, py] = PESSOA
            pessoas_restantes.append([px, py])
            continue
            
        menor_distancia = matriz_distancias[px, py]
        movimentos_possiveis = []
        
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx, ny = px + dx, py + dy
                if 0 <= nx < ALTURA and 0 <= ny < LARGURA:
                    if nova_grade[nx, ny] == PAREDE or nova_grade[nx, ny] == ASSENTO:
                        continue
                    if matriz_distancias[nx, ny] < menor_distancia:
                        movimentos_possiveis.append((matriz_distancias[nx, ny], (nx, ny)))
                        
        movido = False
        if movimentos_possiveis:
            movimentos_possiveis.sort()
            
            for _, (nx, ny) in movimentos_possiveis:
                if nova_grade[nx, ny] == SAIDA:
                    if random.random() > 0.5: 
                        movido = True
                        break
                    else:
                        nova_grade[px, py] = PESSOA
                        pessoas_restantes.append([px, py])
                        movido = True
                        break
                elif nova_grade[nx, ny] == ESPACO_LIVRE:
                    nova_grade[nx, ny] = PESSOA
                    pessoas_restantes.append([nx, ny])
                    movido = True
                    break
                    
        if not movido:
            if matriz_distancias[px, py] < 12:
                opcoes_pressao = []
                for dx in [-1, 0, 1]:
                    for dy in [-1, 0, 1]:
                        nx, ny = px + dx, py + dy
                        if 0 <= nx < ALTURA and 0 <= ny < LARGURA:
                            if nova_grade[nx, ny] == ESPACO_LIVRE and matriz_distancias[nx, ny] <= menor_distancia + 1.5:
                                opcoes_pressao.append((matriz_distancias[nx, ny], (nx, ny)))
                if opcoes_pressao:
                    opcoes_pressao.sort()
                    bx, by = opcoes_pressao[0][1]
                    nova_grade[bx, by] = PESSOA
                    pessoas_restantes.append([bx, by])
                    movido = True
                    
        if not movido:
            nova_grade[px, py] = PESSOA
            pessoas_restantes.append([px, py])

    grade = nova_grade
    pessoas[:] = pessoas_restantes
    
    evacuados_ate_agora = total_inicial - len(pessoas)
    historico_evacuados.append(evacuados_ate_agora)
    
    imagem.set_array(grade)
    ax.set_title(f"Evacuação de Alta Densidade - Iteração {frame} | Salvos: {evacuados_ate_agora}/{total_inicial}")
    return [imagem]

mapa_cores = ListedColormap(["#FFFFFF", "#333333", "#8B5A2B", "#FF0000", "#00FF00"])

fig, ax = plt.subplots(figsize=(11, 9))
imagem = ax.imshow(grade, cmap=mapa_cores, vmin=0, vmax=4)

ax.set_xticks([])
ax.set_yticks([])

animacao = FuncAnimation(
    fig,
    atualizar,
    frames=ITERACOES_MAX,
    interval=80,
    repeat=False
)

plt.show()

plt.figure(figsize=(10, 5))
plt.plot(historico_evacuados, color="red", linewidth=2, label="Pedestres Evacuados")
plt.axhline(y=total_inicial, color="black", linestyle="--", label="Total Inicial")
plt.xlabel("Iterações")
plt.ylabel("Pessoas Fora")
plt.title("Curva de Escoamento sob Compressão e Bloqueio Dinâmico")
plt.legend()
plt.grid(True, linestyle=":")
plt.show()