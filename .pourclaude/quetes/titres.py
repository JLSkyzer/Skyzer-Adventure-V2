"""Titres gagnés aux grands jalons : quête -> (id du titre, français, anglais, couleur).

generer.py ajoute la récompense à la quête et le titre à config/skyzer_beyond/titles/titles.json.
"""
OR, SEVE, ETOILES, MAGIE, ROUGE = '#fbbf24', '#34d399', '#38bdf8', '#a855f7', '#ef4444'

TITRES = {
    'act_ciel_fusee': ('pilote_des_etoiles', 'Pilote des Étoiles', 'Star Pilot', ETOILES),
    'act_cite_echo': ('voix_retrouvee', 'Voix retrouvée', 'Voice Regained', ETOILES),
    'cb_forge_maitre': ('maitre_d_armes', "Maître d'armes", 'Weapons Master', ROUGE),
    'cb_boss_dragon': ('fleau_des_dragons', 'Fléau des dragons', 'Dragon Bane', ROUGE),
    'cb_mait_armure': ('armure_noire', 'Armure noire', 'Dark Armour', ROUGE),
    'cb_arp_tourment': ('briseur_de_tourments', 'Briseur de tourments', 'Torment Breaker', ROUGE),
    'cb_mer_ver': ('chasseur_du_vide', 'Chasseur du vide', 'Void Hunter', ROUGE),
    'cr_gare': ('chef_de_gare', 'Chef de gare', 'Stationmaster', OR),
    'cr_jauge': ('contremaitre', 'Contremaître', 'Foreman', OR),
    'ind_mineur': ('coeur_de_mine', 'Cœur de mine', 'Heart of the Mine', OR),
    'ind_mekasuit': ('cuirasse', 'Cuirassé', 'Ironclad', OR),
    'ind_fusion_allumage': ('allumeur_de_soleil', 'Allumeur de soleil', 'Sun Lighter', OR),
    'en_matiere_noire': ('main_noire', 'Main noire', 'Dark Hand', OR),
    'en_oc_robot': ('programmeur', 'Programmeur', 'Programmer', OR),
    'eng_au_station': ('roi_de_la_route', 'Roi de la route', 'King of the Road', OR),
    'mag_gaia': ('vainqueur_de_gaia', 'Vainqueur de Gaïa', 'Gaia Vanquisher', MAGIE),
    'mag_maitre': ('archimage', 'Archimage', 'Archmage', MAGIE),
    'exp_vol': ('maitre_du_ciel', 'Maître du ciel', 'Sky Master', ETOILES),
    'exp_celeste': ('defieur_du_ciel', 'Défieur du ciel', 'Sky Challenger', ETOILES),
    'co_sac_netherite': ('grand_portefaix', 'Grand portefaix', 'Great Porter', OR),
    'df_ancien': ('ancien', 'Ancien', 'Elder', OR),
    'dv_maitre': ('maitre_marchand', 'Maître marchand', 'Master Merchant', SEVE),
    'vie_pla_festin': ('grand_chef', 'Grand chef', 'Head Chef', SEVE),
    'vie_eve_eveille': ('main_verte', 'Main verte', 'Green Thumb', SEVE),
    'vie_com_auto': ('negociant', 'Négociant', 'Trader', SEVE),
    'vie_mem_ruines': ('heritier_des_skyzer', 'Héritier des Skyzer', 'Heir of the Skyzer', ETOILES),
}
