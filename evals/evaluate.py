import json
from ai.app import search

queries = json.load(open("evals/queries.json"))
recall_total = 0
mrr_total = 0

for item in queries:
    titles = [movie["title"] for movie in search(item["query"])]

    rank = None
    for position, title in enumerate(titles, start= 1):
        if title in item["expected"]:
            rank = position
            break
    if rank is not None:
        recall_total += 1
        mrr_total += 1 / rank
    print(f"{rank or '-':>3} {item['query']}")
print("Recall@10:", round(recall_total / len(queries), 2))
print("MRR:", round(mrr_total / len(queries), 2))
