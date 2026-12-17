import os

CARD = """MIDNIGHT SARDINE-LEMON SPAGHETTI — 1 bowl, 12 min
Silky, salty, lemon-bright, crisp-crumbed.

100 g spaghetti
1 tin sardines in olive oil (~100 g drained), oil reserved
30 g panko or dry breadcrumbs
2 garlic cloves, sliced; 1/2 tsp chilli flakes
1/2 lemon: zest + 15 ml juice (or 2 tsp vinegar)
1 tsp fine salt; black pepper

1. Boil 1 L water with the salt; cook pasta 1 min shy of packet time. Save pasta water.
2. Medium heat: toast crumbs in 1 tbsp sardine oil, 2 min, to deep gold. Set aside.
3. Low heat: 1 tbsp sardine oil + garlic + chilli, 60-90 sec, fragrant, not brown.
4. Add sardines in big chunks; warm 1 min.
5. Add pasta + 80 ml pasta water; toss hard 60 sec until glossy and clinging.
6. Off heat: lemon zest and juice, plenty of pepper. Top with crumbs.

Pro tip: lemon goes in off the heat, sardines stay chunky — cooked lemon dulls, mashed sardines go grey and fishy; late and chunky stays bright and rich.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(CARD)
os.chmod(path, 0o644)
print(CARD, end="")
