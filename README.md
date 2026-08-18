# HA Diagnostic Center — Community Edition V1.0.0

**HA Diagnostic Center** est une interface Lovelace de diagnostic pour Home Assistant, pensée comme un cockpit technique compact : configuration, usages, dépendances, alarme et énergie.

## Ce qui est inclus

- `dashboard/HA_DIAGNOSTIC_CENTER_PUBLIC.yaml` : carte Lovelace communautaire, nettoyée et générique ;
- `docs/INSTALLATION.md` : installation pas à pas ;
- `docs/CONTRAT_BACKEND.md` : liste exacte des capteurs et scripts attendus ;
- `docs/CONFIDENTIALITE.md` : règles de confidentialité appliquées avant publication ;
- `POST_FACEBOOK.txt` : texte court prêt à partager ;
- `VALIDATION.txt` : résultats des contrôles YAML / JavaScript / confidentialité ;
- `CHANGELOG.md` : historique de version.

## Important — interface uniquement

La V1.0.0 publiée ici contient **l'interface Lovelace**. Les moteurs backend qui produisent les capteurs d'audit et les scripts d'analyse ne faisaient pas partie du fichier source communautaire.

Cette édition ne prétend donc pas être autonome : pour obtenir les scores et les boutons fonctionnels, il faut créer ou adapter les entités décrites dans [`docs/CONTRAT_BACKEND.md`](docs/CONTRAT_BACKEND.md).

Le dashboard attend actuellement **13 références backend** : 6 capteurs et 7 scripts.

## Fonctions affichées

- audit configuration et inventaire ;
- analyse des usages et commandes ;
- dépendances et niveau de risque ;
- audit alarme ;
- audit chauffe-eau / énergie ;
- score de synthèse ;
- état global et bandeau de mise à jour ;
- boutons de lancement des audits raccordés à des scripts Home Assistant.

## Pré-requis

- Home Assistant ;
- `custom:button-card` installé et chargé dans Lovelace ;
- les capteurs/scripts backend décrits dans le contrat, ou leurs équivalents adaptés à votre installation.

## Installation rapide

1. Ouvrez [`docs/INSTALLATION.md`](docs/INSTALLATION.md).
2. Vérifiez ou adaptez les `entity_id` du contrat backend.
3. Ajoutez une carte manuelle dans votre dashboard Home Assistant.
4. Copiez le contenu complet de `dashboard/HA_DIAGNOSTIC_CENTER_PUBLIC.yaml`.
5. Enregistrez puis testez les boutons un par un.

## Sécurité

La carte est conçue pour afficher des diagnostics et appeler des scripts d'analyse. Les scripts raccordés devraient rester en **lecture seule** si vous souhaitez conserver ce comportement. Ne branchez pas ces boutons sur des commandes d'équipements sans avoir vérifié leur contenu.

## Confidentialité

La version publique ne contient volontairement aucun nom de personne, adresse e-mail, identifiant de téléphone, adresse IP, UUID utilisateur, caméra personnelle, localisation ou service mobile personnel.

Les identifiants de scripts communautaires utilisent le préfixe neutre `ha_diag_`.

## Version

**V1.0.0 — Community Edition**

Cette version correspond au cockpit communautaire initial. Le backend complet pourra faire l'objet d'une version future distincte si les moteurs d'audit sont généralisés et documentés.
