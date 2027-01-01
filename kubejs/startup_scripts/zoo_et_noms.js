// Relâcher au lance-filet : même drapeau que zoo_mobcatcher.js, posé avant l'impact.
ForgeEvents.onEvent('net.minecraftforge.event.entity.ProjectileImpactEvent', event => {
    const projectile = event.getProjectile();
    if (!String(projectile.type).startsWith('mobcatcher:')) return;
    const stack = projectile.stack;
    if (!stack || !stack.nbt || !stack.nbt.contains('entity_holder')) return;
    stack.nbt.getCompound('entity_holder').putBoolean('PersistenceRequired', true);
});

// Client : pas de nom flottant au-dessus des créatures (joueurs, villageois, gardes et PNJ CustomNPCs conservés).
if (Platform.isClientEnvironment()) {
    ForgeEvents.onEvent('net.minecraftforge.client.event.RenderNameTagEvent', event => {
        const entity = event.getEntity();
        const type = String(entity.type);
        if (!entity.isLiving() || entity.isPlayer()) return;
        if (type == 'minecraft:armor_stand' || type.startsWith('customnpcs:')) return;
        if (type == 'minecraft:villager' || type == 'minecraft:wandering_trader' || type.startsWith('guardvillagers:')) return;
        event.setResult(Java.loadClass('net.minecraftforge.eventbus.api.Event$Result').DENY);
    });
}
