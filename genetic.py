import random

def solve_ga(target_len, pop_size=10, generations=20):
    # Create initial population
    pop = [[random.randint(0, 1) for _ in range(target_len)] for _ in range(pop_size)]
    
    for gen in range(generations):
        pop = sorted(pop, key=lambda x: sum(x), reverse=True)
        
        #Crossover (Mix top two parents)
        parent1, parent2 = pop[0], pop[1]
        child = parent1[:target_len//2] + parent2[target_len//2:]
        
        #Mutation (10% chance)
        if random.random() < 0.1:
            idx = random.randint(0, target_len-1)
            child[idx] = 1 - child[idx]
        
        # Replace the worst individual
        pop[-1] = child
        print(f"Gen {gen}: Best Fitness = {sum(pop[0])}/{target_len}")
        
    return pop[0]

print("Example 1 (10-bit evolution):")
solve_ga(10)

print("\nExample 2 (20-bit evolution):")
solve_ga(20)