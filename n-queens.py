import random

# ---------------------- Representación ----------------------
# Cromosoma = permutación de [0..n-1], donde índice = columna y valor = fila

def random_chromosome(n):
    chromosome = list(range(n))
    random.shuffle(chromosome)
    return chromosome

# ---------------------- Fitness ----------------------
# Minimizar conflictos en diagonales
def fitness(chromosome):
    conflicts = 0
    n = len(chromosome)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1
    return -conflicts

# ---------------------- Selección ----------------------
def tournament_selection( population, k = 3):
    selected = random.sample(population, k)
    selected.sort(key = lambda c: fitness(c), reverse=True)
    return selected[0]

# ---------------------- Crossover ----------------------
# Order Crossover (OX) adaptado a permutaciones
def crossover_ox(parent_1, parent_2):
    n = len(parent_1)
    a, b = sorted(random.sample(range(n), 2))
    child = [None] * n
    child[a:b] = parent_1[a:b]

    fill = [x for x in parent_2 if x not in child]
    j = 0
    for i in range(n):
        if child[i] is None:
            child[i] = fill[j]
            j += 1
    return child

# ---------------------- Mutación ----------------------
def mutate_swap(chromosome):
    a, b = random.sample(range(len(chromosome)), 2)
    chromosome[a], chromosome[b] = chromosome[b], chromosome[a]
    return chromosome

# ---------------------- Visualización ----------------------
def print_board(chrom):
    n = len(chrom)
    for r in range(n):
        row = ["Q" if chrom[c] == r else "." for c in range(n)]
        print(" ".join(row))
    print()

# ---------------------- Algoritmo Evolutivo (μ + λ) ----------------------
def evolutionary_algorithm(n=8, mu=50, lam=100, generations=1000, mutation_rate=0.2):
    # Inicializar población
    population = [random_chromosome(n) for _ in range(mu)]

    for gen in range(generations):
        offspring = []
        for _ in range(lam):
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            child = crossover_ox(p1, p2)
            if random.random() < mutation_rate:
                child = mutate_swap(child)
            offspring.append(child)

        # Estrategia (μ + λ): elegir los mejores de padres+hijos
        population = population + offspring
        population.sort(key=lambda c: fitness(c), reverse=True)
        population = population[:mu]

        best = population[0]
        best_fit = fitness(best)

        print(f"Gen {gen}: Mejor fitness = {best_fit}")
        if best_fit == 0:
            print("\n¡Solución encontrada!")
            print(best)
            print_board(best)
            return best

    print("No se encontró solución en el número de generaciones dado.")
    return None


if __name__ == "__main__":
    n = int(input("Número de reinas: "))
    solution = evolutionary_algorithm(n=n, mu=50, lam=100, generations=2000, mutation_rate=0.3)
