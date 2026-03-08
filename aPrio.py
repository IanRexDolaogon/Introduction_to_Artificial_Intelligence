def get_frequent_itemsets(transactions, min_support):
    counts = {}
    for transaction in transactions:
        for item in transaction:
            item_set = frozenset([item])
            counts[item_set] = counts.get(item_set, 0) + 1

    num_transactions = len(transactions)
    frequent_itemsets = {item: count for item, count in counts.items() 
                          if (count / num_transactions) >= min_support}
    
    all_frequent = dict(frequent_itemsets)
    current_frequent = list(frequent_itemsets.keys())
    k = 2
    
    while current_frequent:
        candidates = set()
        for i in range(len(current_frequent)):
            for j in range(i + 1, len(current_frequent)):
                new_candidate = current_frequent[i] | current_frequent[j]
                if len(new_candidate) == k:
                    candidates.add(new_candidate)
        
        # Count Step
        candidate_counts = {}
        for transaction in transactions:
            transaction_set = set(transaction)
            for cand in candidates:
                if cand.issubset(transaction_set):
                    candidate_counts[cand] = candidate_counts.get(cand, 0) + 1
        
        # Prune Step
        current_frequent = [cand for cand, count in candidate_counts.items() 
                            if (count / num_transactions) >= min_support]
        
        for cand in current_frequent:
            all_frequent[cand] = candidate_counts[cand]
        k += 1
        
    return all_frequent

dataset_1 = [
    ["Milk", "Bread", "Eggs"],
    ["Milk", "Bread"],
    ["Bread", "Butter"],
    ["Milk", "Bread", "Butter"],
    ["Milk", "Eggs"]
]

print("Example 1: Grocery Store Patterns (min_support=0.5)")
results_1 = get_frequent_itemsets(dataset_1, 0.5)
for itemset, count in results_1.items():
    print(f"Items: {set(itemset)}, Support: {count/len(dataset_1):.2f}")

print("-" * 30)

dataset_2 = [
    ["Action", "SciFi", "Drama"],
    ["Action", "SciFi"],
    ["Comedy", "Drama"],
    ["Action", "SciFi", "Comedy"],
    ["Action", "Drama"]
]

print("Example 2: Streaming Genre Correlation (min_support=0.6)")
results_2 = get_frequent_itemsets(dataset_2, 0.6)
for itemset, count in results_2.items():
    print(f"Genres: {set(itemset)}, Support: {count/len(dataset_2):.2f}")