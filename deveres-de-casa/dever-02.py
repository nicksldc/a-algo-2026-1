import time
import sys

# Aumentando o limite de recursão padrão do Python para evitar erros com n=1000
sys.setrecursionlimit(2000)

# Função recursiva para calcular o fatorial [cite: 510]
def fatorial(n):
    # Caso base: se n for 0, o fatorial é 1 [cite: 432, 433]
    if n == 0:
        return 1
    # Chamada recursiva: multiplica n pelo fatorial de n-1 [cite: 434, 435]
    else:
        return n * fatorial(n - 1)

# Lendo um número inteiro do usuário (atendendo ao requisito inicial) [cite: 509]
numero_usuario = int(input("Digite um número inteiro para calcular o fatorial: "))
print(f"O fatorial de {numero_usuario} é: {fatorial(numero_usuario)}")

# Medindo o tempo de execução para os valores exigidos (10, 100, 500 e 1000) [cite: 512]
valores_n = [10, 100, 500, 1000]

print("\n--- Resultados do Tempo de Execução ---")
for n in valores_n:
    inicio = time.perf_counter()  # Inicia o cronômetro
    
    fatorial(n)                   # Executa o cálculo do algoritmo [cite: 510]
    
    fim = time.perf_counter()     # Para o cronômetro
    tempo_execucao = fim - inicio # Calcula a diferença de tempo
    
    # Exibe o resultado formatado
    print(f"Tempo de execução para n={n}: {tempo_execucao:.7f} segundos")


#A análise assintotica do algoritmo recursivo de fatorial demonstra uma complexidade de tempo linear, chamada O(n). Como a função realiza uma operaççao constante a cada chamada recuursiva, sua realação de recorrência é resultado da fórmula Tn = Tn-1 + 1. Ao generalizarmos para 1 = k, e k como o tamanho total da entrada n para encontrar o custo até o caso base, temos a fórmula Tn = Tn-n + n -> Tn= n, o que comprova o que o tempo de execução cresce de junto ao valor de entrada. 