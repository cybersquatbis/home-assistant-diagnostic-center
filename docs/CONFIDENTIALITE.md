# Confidentialité — édition communautaire

Cette version publique a été préparée pour pouvoir être partagée sans exposer les détails privés de l'installation d'origine.

Les éléments personnels ont été retirés ou remplacés par des références génériques avant publication, notamment :

- noms de personnes ;
- adresses e-mail ;
- adresses IP locales ;
- identifiants de téléphone et services de notification personnels ;
- `device_id` et UUID utilisateurs ;
- localisations privées ;
- noms de scripts propres à l'installation d'origine.

Les scripts attendus par la carte utilisent désormais le préfixe neutre `ha_diag_`.

## Avant de repartager votre version

Si vous adaptez le dashboard à votre installation puis souhaitez le publier, relisez le YAML avant diffusion. Des `entity_id`, URL locales, noms de pièces ou appareils peuvent révéler des informations personnelles même lorsqu'aucun mot de passe n'est présent.

Ne publiez jamais un export brut de `.storage`, de secrets, de tokens ou d'identifiants d'accès Home Assistant.
