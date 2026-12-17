import os

TEXT = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 10g honey or syrup, 120g ice.
1. Sift matcha into a bowl, add 75°C water, whisk fast in a W for 20 seconds until glossy and frothy, no lumps. Stir in sweetener until dissolved.
2. Put ice and milk in a tall glass.
3. Pour matcha slowly over the back of a spoon so it layers on top. Stir to drink.
Tip: 75°C, never boiling, keeps matcha sweet, not bitter; 4:60:180 stays balanced as ice melts.
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(TEXT)
os.chmod(path, 0o644)
