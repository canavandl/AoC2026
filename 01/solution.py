from collections import Counter
from functools import reduce

def top_n_common(ids: list[int], reverse=False, n=3):
    counter = Counter(ids)
    all_counts = sorted(counter.items(), key=lambda x: x[1], reverse=reverse)
    top_n = [i for (i, _) in all_counts[:n]]
    return reduce(lambda x, y: x * y, top_n)

if __name__ == "__main__":
    with open("./input.txt") as f:
        all_ids = [int(id) for id in f.readlines()]        
        top_three = top_n_common(all_ids, reverse=True, n=3)
        print(f"Top 3 MatSum: {top_three}")
        bottom_three = top_n_common(all_ids, reverse=False, n=3)
        print(f"Bottom 3 MatSum: {bottom_three}")
