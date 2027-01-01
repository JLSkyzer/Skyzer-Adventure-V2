// Zoo : une créature relâchée par un Mob Catcher ne disparaît plus (PersistenceRequired).
// Le drapeau est posé sur les données capturées juste avant le relâcher.

// Relâcher à la main sur un bloc
BlockEvents.rightClicked(event => {
    const stack = event.item;
    if (stack.id != 'mobcatcher:net' || !stack.nbt || !stack.nbt.contains('entity_holder')) return;
    stack.nbt.getCompound('entity_holder').putBoolean('PersistenceRequired', true);
});
