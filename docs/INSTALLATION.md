# Installation

## 1. Pré-requis interface

Cette carte utilise `custom:button-card`. Il doit être installé et chargé dans Home Assistant avant d'ajouter la carte.

## 2. Vérifier le backend

Ouvrir `CONTRAT_BACKEND.md` et vérifier les 13 entités attendues. Si votre installation utilise d'autres `entity_id`, remplacez simplement les références correspondantes dans le YAML public.

## 3. Ajouter la carte

Dans le tableau de bord cible :

1. Ajouter une carte manuelle.
2. Ouvrir l'éditeur YAML.
3. Copier le contenu complet de `dashboard/HA_DIAGNOSTIC_CENTER_PUBLIC.yaml`.
4. Enregistrer.

## 4. Premier lancement

Avant d'utiliser les boutons d'analyse, vérifier que chacun des scripts `script.ha_diag_*` existe et que son comportement est bien celui attendu.

Les cartes de synthèse peuvent s'afficher même lorsqu'un moteur n'a encore jamais été exécuté, mais les résultats dépendront entièrement des capteurs backend configurés sur votre Home Assistant.

## 5. Conseil de partage

Ne publiez pas un export brut de votre propre tableau de bord sans le relire : un dashboard Home Assistant peut contenir des noms de personnes, des `entity_id` personnalisés, des URL locales, des identifiants d'appareils ou d'autres informations privées.
