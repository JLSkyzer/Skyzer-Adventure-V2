// Immunité temporaire au respawn
// Donne Résistance V (immunité totale) pendant 30 secondes après chaque mort
// Évite le instant-die quand on revient chercher son corpse avec /back

PlayerEvents.respawned(event => {
    event.player.potionEffects.add('minecraft:resistance', 600, 4, false, false);
});
