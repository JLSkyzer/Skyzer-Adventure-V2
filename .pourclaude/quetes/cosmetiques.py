"""Auras gagnées sur de grandes quêtes : quête -> (id, français, anglais, particule, nombre).

generer.py ajoute la récompense à la quête et l'aura à config/skyzer_beyond/cosmetics/cosmetics.json.
"""
AURAS = {
    'act_seve_nether': ('aura_ames', 'Aura des âmes', 'Aura of Souls', 'minecraft:soul_fire_flame', 2),
    'cb_nuit_bilan': ('aura_veilleur', 'Aura du veilleur', "Watcher's Aura", 'minecraft:soul', 1),
    'cb_boss_wither': ('aura_cendres', 'Aura de cendres', 'Ashen Aura', 'minecraft:large_smoke', 1),
    'cb_boss_warden': ('aura_profondeurs', 'Aura des profondeurs', 'Aura of the Deep', 'minecraft:sculk_soul', 1),
    'cb_mer_faille': ('aura_abysses', 'Aura des abysses', 'Aura of the Abyss', 'minecraft:nautilus', 3),
    'cr_vapeur': ('aura_vapeur', 'Aura de vapeur', 'Steam Aura', 'minecraft:cloud', 1),
    'en_fusion': ('aura_etincelles', "Aura d'étincelles", 'Spark Aura', 'minecraft:electric_spark', 3),
    'mag_terrasteel': ('aura_arcanes', 'Aura arcanique', 'Arcane Aura', 'minecraft:enchant', 5),
    'mag_portail': ('aura_portail', 'Aura du passage', 'Aura of Passage', 'minecraft:portal', 5),
    'exp_glacio': ('aura_givre', 'Aura de givre', 'Frost Aura', 'minecraft:snowflake', 2),
    'exp_end': ('aura_vide', 'Aura du vide', 'Void Aura', 'minecraft:reverse_portal', 4),
    'vie_ele_troupeau': ('aura_coeurs', 'Aura des cœurs', 'Heart Aura', 'minecraft:heart', 1),
    'vie_ess_supremium': ('aura_floraison', 'Aura de floraison', 'Blooming Aura', 'minecraft:cherry_leaves', 2),
    'df_pelerin': ('aura_voyageur', 'Aura du voyageur', "Wayfarer's Aura", 'minecraft:wax_on', 2),
}
