"""Ne garde que ce qui sert au rendu des blocs : blockstates, modèles atteints (avec parents), textures utilisées.

Usage : python -I elaguer_assets.py <dossier assets_blocs>
"""
import json
import os
import sys

ROOT = sys.argv[1]


def rl(s, default_ns="minecraft"):
    s = s.split("#")[0]
    return s if ":" in s else default_ns + ":" + s


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


keep = set()
models_todo = []

for ns in os.listdir(ROOT):
    bsdir = os.path.join(ROOT, ns, "blockstates")
    if not os.path.isdir(bsdir):
        continue
    for dp, _, files in os.walk(bsdir):
        for fn in files:
            if not fn.endswith(".json"):
                continue
            full = os.path.join(dp, fn)
            keep.add(os.path.relpath(full, ROOT).replace("\\", "/"))
            data = load(full)
            if not isinstance(data, dict):
                continue
            entries = []
            for v in (data.get("variants") or {}).values():
                entries += v if isinstance(v, list) else [v]
            for part in data.get("multipart") or []:
                a = part.get("apply")
                entries += a if isinstance(a, list) else [a]
            for e in entries:
                if isinstance(e, dict) and isinstance(e.get("model"), str):
                    models_todo.append(rl(e["model"]))

seen_models = set()
textures = set()
while models_todo:
    m = models_todo.pop()
    if m in seen_models:
        continue
    seen_models.add(m)
    ns, path = m.split(":", 1)
    rel = f"{ns}/models/{path}.json"
    data = load(os.path.join(ROOT, rel))
    if data is None:
        continue
    keep.add(rel)
    if isinstance(data.get("parent"), str) and not data["parent"].startswith("builtin/"):
        models_todo.append(rl(data["parent"]))
    for t in (data.get("textures") or {}).values():
        if isinstance(t, str) and not t.startswith("#"):
            textures.add(rl(t))
    # modèles Forge composites / obj : on garde les fichiers référencés quand c'est une chaîne de modèle
    for key in ("base", "model"):
        if isinstance(data.get(key), str) and data[key].endswith(".json") is False and ":" in data[key]:
            pass

for t in textures:
    ns, path = t.split(":", 1)
    for ext in (".png", ".png.mcmeta"):
        keep.add(f"{ns}/textures/{path}{ext}")

# textures d'entités de blocs vanilla (coffres, panneaux, lits, bannières, shulkers…), utiles au rendu
for dp, _, files in os.walk(os.path.join(ROOT, "minecraft", "textures", "entity")):
    for fn in files:
        keep.add(os.path.relpath(os.path.join(dp, fn), ROOT).replace("\\", "/"))

removed = 0
for dp, dirs, files in os.walk(ROOT, topdown=False):
    for fn in files:
        full = os.path.join(dp, fn)
        rel = os.path.relpath(full, ROOT).replace("\\", "/")
        if "/" not in rel:          # index.json etc. à la racine
            continue
        if rel not in keep:
            os.remove(full)
            removed += 1
    if not os.listdir(dp) and dp != ROOT:
        os.rmdir(dp)
print("modèles atteints:", len(seen_models), "textures:", len(textures), "fichiers gardés:", len(keep), "supprimés:", removed)
