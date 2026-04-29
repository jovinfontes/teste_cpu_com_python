import psutil
import platform

print("\n")
print(f"{'='*10} SISTEMA {'='*10}")
print(f"SO: {platform.system()} {platform.release()}")
print(f"Arquitetura: {platform.machine()}")

print(f"\n{'='*10} PROCESSADOR {'='*10}")
# Nome do processador (pode retornar vazio em alguns sistemas)
print(f"Processador: {platform.processor()}")
print(f"Núcleos Físicos: {psutil.cpu_count(logical=False)}")
print(f"Total de Threads: {psutil.cpu_count(logical=True)}")
print(f"Frequência Atual: {psutil.cpu_freq().current:.2f} MHz")
print(f"Uso de CPU: {psutil.cpu_percent(interval=1)}%")

print(f"\n{'='*10} MEMÓRIA RAM {'='*10}")
vmem = psutil.virtual_memory()
print(f"Total: {vmem.total / (1024**3):.2f} GB")
print(f"Em uso: {vmem.used / (1024**3):.2f} GB ({vmem.percent}%)")
print("\n")

lista = ["Maganata", "Pedro", "Higor","Douglas", "João", "Nicolly"]


print(lista)

for i in lista:
    print(i)

print(lista[0])

print()