import os

CARD = """MIDNIGHT MISO-BUTTER SPAGHETTI — 1 bowl, 11 min
Nutty brown butter, deep miso, sweet peas, chilli heat.

100 g spaghetti
40 g butter
1 tbsp white miso paste
100 g frozen peas
1 tsp chilli crisp (or 1/2 tsp chilli flakes)
1 tsp rice vinegar; 1 tsp sesame seeds; black pepper

1. Boil 1 L water with 1/2 tsp salt; cook pasta 1 min shy of packet time, peas in for the last 60 sec. Drain, saving pasta water.
2. In the last 3 min, medium heat: melt butter, swirling, 2-3 min until amber and nutty-smelling.
3. Off heat: whisk miso, vinegar and 80 ml hot pasta water into the butter.
4. Low heat: pasta and peas back in; toss 60 sec until glossy and clinging.
5. Top with chilli crisp, sesame and plenty of black pepper.

Pro tip: miso never boils — boiling kills its aroma and turns it grainy. Whisked off the heat with hot pasta water, it stays silky and deep.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(CARD)
os.chmod(path, 0o644)
print(CARD, end="")
