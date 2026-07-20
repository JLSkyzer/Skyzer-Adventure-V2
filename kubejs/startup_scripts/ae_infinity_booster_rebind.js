// Fix AEInfinityBooster — Patch ModernFix forge_registry_lambda
//
// Root cause :
//   ModernFix RegistryObjectMixin @Overwrite de get() utilise le champ
//   RegistryObject.value (pas holder) pour retourner l'item.
//   Ce champ est initialisé par updateReference() SEULEMENT si holder.isBound()
//   est vrai au moment de l'appel. Or AEInfinityBooster appelle updateReference()
//   pendant RegisterEvent, avant que le registry soit frozen et les holders bound.
//   Résultat : holder.isBound() == true après freeze → isPresent() == true,
//   MAIS value est toujours null → get() crashe.
//
// Fix : vérifier value via reflection, et si null, forcer updateReference()
//       depuis ClientEvents.init (après freeze du registry, holders tous bound).

ClientEvents.init(event => {
    var aefix_frClass, aefix_modItemsClass;
    var aefix_forgeItems, aefix_infinityCard;
    var aefix_valueField, aefix_currentValue;

    try {
        aefix_frClass       = Java.loadClass('net.minecraftforge.registries.ForgeRegistries');
        aefix_modItemsClass = Java.loadClass('uk.co.hexeption.aeinfinitybooster.setup.ModItems');

        aefix_forgeItems   = aefix_frClass.ITEMS;
        aefix_infinityCard = aefix_modItemsClass.INFINITY_CARD;

        // Vérifier le champ 'value' de RegistryObject — c'est celui utilisé par ModernFix
        // isPresent() est insuffisant car il vérifie 'holder', pas 'value'
        aefix_valueField = aefix_infinityCard.getClass().getDeclaredField('value');
        aefix_valueField.setAccessible(true);
        aefix_currentValue = aefix_valueField.get(aefix_infinityCard);

        if (aefix_currentValue !== null) {
            console.info('[AEFix] INFINITY_CARD.value OK (' + aefix_currentValue + '), rien à faire');
            return;
        }

        // value est null → le holder était pas bound quand updateReference() a été appelé
        console.warn('[AEFix] INFINITY_CARD.value est null (bug ModernFix) — forçage updateReference...');

        // Registry maintenant frozen, tous les holders sont bound → updateReference va setter value correctement
        aefix_infinityCard.updateReference(aefix_forgeItems);

        aefix_currentValue = aefix_valueField.get(aefix_infinityCard);
        if (aefix_currentValue !== null) {
            console.info('[AEFix] Fix OK — INFINITY_CARD.value = ' + aefix_currentValue);
        } else {
            console.error('[AEFix] ÉCHEC : value toujours null après updateReference ! Item absent du registry ?');
        }

    } catch (e) {
        console.error('[AEFix] Erreur : ' + e);
    }
});
