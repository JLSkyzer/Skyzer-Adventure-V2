// QIO de Mekanism retiré (décision de Killian, 27/12/2026) : un disque supermassif contient 16 milliards d'objets.
// Seules les recettes partent : le reste de Mekanism ne change pas, et un bloc QIO déjà posé continue de marcher.
ServerEvents.recipes(event => {
    event.remove({ output: /^mekanism:(portable_)?qio_/ });
});
