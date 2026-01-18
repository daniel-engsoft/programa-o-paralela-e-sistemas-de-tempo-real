import time

tarefas = [
    ("arrumar cama", 1.5),          # Prioridade
    ("dobrar camisas", 1.0),
    ("dobrar calças", 1.2),
    ("limpar chão", 1.8),
    ("ordenar tênis", 0.8),
    ("trocar pilhas", 0.5),
    ("organizar acessórios", 1.0),
]

print("Iniciando tarefas SEQUENCIAIS...\n")
inicio = time.time()

for tarefa, duracao in tarefas:
    print(f"Fazendo tarefa: {tarefa} (leva {duracao}s)")
    time.sleep(duracao)

fim = time.time()
print(f"\nTempo total (sequencial): {fim - inicio:.2f} segundos")