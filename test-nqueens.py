

import random
import time
import statistics

# --- Core functions from n-queens.py ---

def random_chromosome(n):
    chromosome = list(range(n))
    random.shuffle(chromosome)
    return chromosome

def fitness(chromosome):
    conflicts = 0
    n = len(chromosome)
    for i in range(n):
        for j in range(i + 1, n):
            if abs(chromosome[i] - chromosome[j]) == abs(i - j):
                conflicts += 1
    return -conflicts

def tournament_selection(population, k=3):
    selected = random.sample(population, k)
    selected.sort(key=lambda c: fitness(c), reverse=True)
    return selected[0]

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

def mutate_swap(chromosome):
    a, b = random.sample(range(len(chromosome)), 2)
    chromosome[a], chromosome[b] = chromosome[b], chromosome[a]
    return chromosome

# --- Modified GA function for experiment ---

def run_ga_once(n, mu, lam, max_generations, mutation_rate):
    start_time = time.time()
    population = [random_chromosome(n) for _ in range(mu)]

    for gen in range(max_generations):
        best_fit_in_gen = fitness(population[0])
        if best_fit_in_gen == 0:
            end_time = time.time()
            return gen, end_time - start_time

        offspring = []
        for _ in range(lam):
            p1 = tournament_selection(population)
            p2 = tournament_selection(population)
            child = crossover_ox(p1, p2)
            if random.random() < mutation_rate:
                child = mutate_swap(child)
            offspring.append(child)

        population.extend(offspring)
        population.sort(key=lambda c: fitness(c), reverse=True)
        population = population[:mu]

    end_time = time.time()
    # Return None for generations if no solution was found
    return None, end_time - start_time

# --- Experiment Runner ---

if __name__ == "__main__":
    N_VALUES = [6, 8]
    MU_VALUES = [10, 30, 50]
    NUM_RUNS = 10
    MAX_GENERATIONS = 4000
    MUTATION_RATE = 0.05

    for n_val in N_VALUES:
        print(f"\n========================================")
        print(f" EXPERIMENTO PARA N = {n_val}")
        print(f"========================================")
        for mu_val in MU_VALUES:
            lam_val = mu_val * 5
            
            generations_results = []
            times_results = []
            
            print(f"\n--- Ejecutando con mu={mu_val}, lam={lam_val} ---")
            
            for i in range(NUM_RUNS):
                generations, duration = run_ga_once(
                    n=n_val,
                    mu=mu_val,
                    lam=lam_val,
                    max_generations=MAX_GENERATIONS,
                    mutation_rate=MUTATION_RATE
                )
                
                if generations is not None:
                    generations_results.append(generations)
                    times_results.append(duration)
                    print(f"  Run {i+1}/{NUM_RUNS}: Solución en {generations} generaciones ({duration:.4f}s)")
                else:
                    print(f"  Run {i+1}/{NUM_RUNS}: No se encontró solución en {MAX_GENERATIONS} generaciones.")

            if generations_results:
                avg_gens = statistics.mean(generations_results)
                avg_time = statistics.mean(times_results)
                success_rate = len(generations_results) / NUM_RUNS * 100
                
                print(f"\n  Resultados para mu={mu_val}:")
                print(f"    - Tasa de mutación: {MUTATION_RATE}")
                print(f"    - Tasa de éxito: {success_rate:.0f}%")
                print(f"    - Promedio de Generaciones: {avg_gens:.2f}")
                print(f"    - Tiempo Promedio de Ejecución: {avg_time:.4f}s")
            else:
                print(f"\n  Resultados para mu={mu_val}: No se encontró ninguna solución.")


