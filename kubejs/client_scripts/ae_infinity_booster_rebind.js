// Fix AEInfinityBooster — Patch POST-RegistrySync (connexion serveur)
//
// Confirmé : Forge RegistrySync réinitialise INFINITY_CARD.value à null lors du login.
// updateReference() n'est pas exposé en mode CLIENT → on sette value+holder par reflection.

ClientEvents.loggedIn(event => {
    var aefix_frClass, aefix_modItemsClass;
    var aefix_forgeItems, aefix_infinityCard;
    var aefix_valueField, aefix_holderField;

    try {
        aefix_frClass       = Java.loadClass('net.minecraftforge.registries.ForgeRegistries');
        aefix_modItemsClass = Java.loadClass('uk.co.hexeption.aeinfinitybooster.setup.ModItems');

        aefix_forgeItems   = aefix_frClass.ITEMS;
        aefix_infinityCard = aefix_modItemsClass.INFINITY_CARD;

        var aefix_roClass = aefix_infinityCard.getClass();
        aefix_valueField  = aefix_roClass.getDeclaredField('value');
        aefix_holderField = aefix_roClass.getDeclaredField('holder');
        aefix_valueField.setAccessible(true);
        aefix_holderField.setAccessible(true);

        if (aefix_valueField.get(aefix_infinityCard) !== null) {
            console.info('[AEFix-Login] INFINITY_CARD.value OK, rien à faire');
            return;
        }

        console.warn('[AEFix-Login] INFINITY_CARD.value null — rebind par reflection...');

        // Trouver le holder dans ForgeRegistries.ITEMS
        var aefix_foundHolder = null;
        for (var aefix_rl of aefix_forgeItems.getKeys()) {
            if (aefix_rl.toString() === 'aeinfinitybooster:infinity_card') {
                var aefix_opt = aefix_forgeItems.getDelegate(aefix_rl);
                if (aefix_opt.isPresent()) aefix_foundHolder = aefix_opt.get();
                break;
            }
        }

        if (aefix_foundHolder === null) {
            console.error('[AEFix-Login] Item introuvable dans ForgeRegistries !');
            return;
        }

        if (!aefix_foundHolder.isBound()) {
            console.error('[AEFix-Login] Holder trouvé mais non-bound !');
            return;
        }

        // Setter holder ET value via reflection
        aefix_holderField.set(aefix_infinityCard, aefix_foundHolder);
        aefix_valueField.set(aefix_infinityCard, aefix_foundHolder.value());

        var aefix_check = aefix_valueField.get(aefix_infinityCard);
        if (aefix_check !== null) {
            console.info('[AEFix-Login] Fix OK — INFINITY_CARD.value = ' + aefix_check);
        } else {
            console.error('[AEFix-Login] ECHEC : value toujours null !');
        }

    } catch (e) {
        console.error('[AEFix-Login] Erreur : ' + e);
    }
});
