from mpi4py import MPI 
import time

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

tarefas = [
    ("arrumar cama", 1.5),
    ("dobrar camisas", 1.0),
    ("dobrar calcas", 1.2),
    ("limpar chao", 1.8),
    ("ordenar tenis", 0.8),
    ("organizar acessórios", 1.2),
]

if rank == 0:
    print("Tarefas paralelas com escalonamento\n")
    inicio = MPI.Wtime()

    # Para garantir que a tarefa arrumar cama seja a prioridade
    tarefas_ordenadas = [tarefas[0]] + tarefas[1:]
    partes = [[] for _ in range(size)]
    partes[0].append(tarefas_ordenadas[0]) #Arruama a cama

    # Distribui as tarefas em iguais fatias de tempo 
    for i, tarefa in enumerate(tarefas_ordenadas[1:]):
        partes[(i + 1) % size].append(tarefa)

else:
    partes = None

#Distribui as tarefas para cada processo
minhas_tarefas = comm.scatter(partes, root=0)

for tarefa, duracao in minhas_tarefas:
    print(f"[Processo {rank}] Fazendo tarefa: {tarefa} (leva {duracao}s)")
    time.sleep(duracao)

comm.Barrier() #Espera todos os processos terminarem

if rank == 0:
    fim = MPI.Wtime()
    print(f"\nTempo total (paralelo): {fim - inicio: .2f} segundos")