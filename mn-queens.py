import random
import numpy as np

def random_chromosome(n, m):
    return [random.randint(0, m-1) for _ in range(n)]

def fitness(chrom):
    conflicts = 0
    n = len(chrom)
    for i in range(n):
        for j in range(i+1, n):
            if chrom[i] == chrom[j]:
                conflicts += 1
            if abs(chrom[i] - chrom[j]) == abs(i - j):
                conflicts += 1
    return -conflicts


def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    selected.sort(key=lambda c: fitness(c), reverse=True)
    return selected[0]

def crossover(p1, p2):
    point = random.randint(1, len(p1)-1)
    return p1[:point] + p2[point:]

def mutate(chrom, m):
    idx = random.randint(0, len(chrom)-1)
    chrom[idx] = random.randint(0, m-1)
    return chrom

def print_board(chrom, m):
    board = np.full((m, m), ".", dtype=str)
    for row, col in enumerate(chrom):
        board[row, col] = "Q"
    for row in board:
        print(" ".join(row))
    print()

# Algoritmo Evolutivo
def evolutionary_algorithm(n=8, m=8, mu=50, lam=100, generations=1000, mutation_rate=0.2):
    population = [random_chromosome(n, m) for _ in range(mu)]

    for gen in range(1, generations + 1):
        offspring = []
        for _ in range(lam):
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            child = crossover(p1, p2)
            # Le agrega cierta probalidad de mutar (20% casos muta)
            if random.random() < mutation_rate:
                child = mutate(child, m)
            offspring.append(child)

        # Estrategia (μ + λ)
        population = population + offspring
        population.sort(key=lambda c: fitness(c), reverse=True)
        population = population[:mu]

        best = population[0]
        best_fit = fitness(best)

        print(f"Gen {gen}: Mejor fitness = {best_fit}")
        if best_fit == 0:
            print("\n¡Solución encontrada!")
            print(best)
            print_board(best, m)
            return best

    print("No se encontró solución en el número de generaciones dado.")
    return None

# ---------------------- Ejecución ----------------------
if __name__ == "__main__":
    n = int(input("Número de reinas: "))
    m = int(input("Dimensión del tablero (MxM): "))
    solution = evolutionary_algorithm(n=n, m=m, mu=50, lam=100, generations=2000, mutation_rate=0.3)
