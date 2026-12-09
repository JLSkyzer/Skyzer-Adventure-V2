"""Extrait blockstates, modèles et textures de blocs de tous les jars d'une instance (+ jar vanilla).

Usage : python -I extraire_assets.py <dossier_mods> <jar_vanilla> <dossier_dump> <sortie>
"""
import io
import json
import os
import re
import sys
import zipfile

MODS, VANILLA, DUMP, OUT = sys.argv[1:5]

RX = re.compile(r"^assets/([a-z0-9_.\-]+)/(blockstates/.+\.json|models/.+\.json|textures/.+\.(png|png\.mcmeta))$")

written = {}   # chemin relatif -> source
conflicts = 0
sources = {}   # namespace -> set(jar)


def handle_zip(zf, label, override):
    global conflicts
    for name in zf.namelist():
        if name.endswith("/"):
            continue
        if name.startswith("META-INF/jarjar/") and name.endswith(".jar"):
            try:
                with zipfile.ZipFile(io.BytesIO(zf.read(name))) as inner:
                    handle_zip(inner, label + "!" + os.path.basename(name), override)
            except zipfile.BadZipFile:
                pass
            continue
        m = RX.match(name)
        if not m:
            continue
        ns, rest = m.group(1), m.group(2)
        # textures : on garde tout ce qui peut servir à un bloc (block, blocks, et le reste référencé plus tard)
        rel = f"{ns}/{rest}"
        if rel in written and not override:
            conflicts += 1
            continue
        dest = os.path.join(OUT, ns, rest)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(zf.read(name))
        written[rel] = label
        sources.setdefault(ns, set()).add(label)


jars = sorted(j for j in os.listdir(MODS) if j.endswith(".jar"))
for j in jars:
    try:
        with zipfile.ZipFile(os.path.join(MODS, j)) as zf:
            handle_zip(zf, j, override=False)
    except zipfile.BadZipFile:
        print("jar illisible :", j)
# vanilla en dernier et prioritaire pour l'espace minecraft (comme le jeu sans resource pack)
with zipfile.ZipFile(VANILLA) as zf:
    handle_zip(zf, "minecraft-1.20.1.jar", override=True)

# Index : un bloc = un fichier blockstates/<id>.json
names = {}
for ns in os.listdir(DUMP):
    bj = os.path.join(DUMP, ns, "block.json")
    if os.path.isfile(bj):
        try:
            data = json.load(open(bj, encoding="utf-8"))
            for bid, info in data.items():
                names[bid] = info.get("display_name")
        except Exception:
            pass

index = {}
for rel, src in written.items():
    ns, kind, *rest = rel.split("/")
    if kind == "blockstates":
        bid = ns + ":" + "/".join(rest)[:-5]
        index[bid] = {"source": src, "blockstate": rel, "nom": names.get(bid)}
sans_blockstate = sorted(b for b in names if b not in index)

json.dump(dict(sorted(index.items())), open(os.path.join(OUT, "index.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
json.dump(sans_blockstate, open(os.path.join(OUT, "blocs_sans_blockstate.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("jars:", len(jars), "fichiers:", len(written), "blocs indexés:", len(index),
      "namespaces:", len(sources), "conflits ignorés:", conflicts, "blocs du dump sans blockstate:", len(sans_blockstate))
