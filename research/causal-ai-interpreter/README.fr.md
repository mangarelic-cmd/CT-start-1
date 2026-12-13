# L'interpréteur causal IA — E18

[English](README.md) · [Provenance](DATA.md) · [Audit rapide](verify.py)

**De la distinction manquante à la continuation : une méthode hybride d'interprétation et d'intervention neuronales**

Démonstrateur borné d'interprétabilité mécaniste issu de la Théorie causale (CT), regroupant 149 modules. Il vise à déterminer la distinction manquante, neutraliser le bruit relativement à la fonction, isoler le porteur et éprouver son transport vers la continuation. Une lecture exacte ne garantit pas la capacité d'écrire la même information.

| Épreuve | Résultat | Limite |
|---|---|---|
| E11 : neutralisation fonctionnelle | 198/300 → 224/300 ; 31 corrections, 5 régressions | Rétrospectif ; 17 des 26 gains nets dans la ronde 1 |
| M132 : lecteur parcimonieux | 234/234 sur 8 des 1 536 coordonnées, facteur 192 | Lecteur borné, non coût total du modèle |
| M138 : écriture symbolique | 5/17 renversements admissibles à 32 coordonnées, contre 1/17 aléatoire | Les mêmes cinq cas que le comparateur logits ; sans donneur cible ; admissibilité = accord lecteur/modèle |
| M149 : langage naturel | 3/4 cibles inversées, 4/4 gardes préservées, 1/2 succès conjoints | Une paire, donneur connu ; normes différentes entre interventions |
| M146 : sélection hybride | 32/36 contre 31/36 pour le meilleur secours conventionnel | Rétrospectif |

## Exécution

```bash
git clone https://github.com/mangarelic-cmd/CT-start-1.git
cd CT-start-1/research/causal-ai-interpreter
python verify.py
```

Aucun modèle ni GPU nécessaire : ce programme recalcule les résultats à partir des champs sélectionnés des mesures archivées. Ce n'est pas une nouvelle inférence.

## Méthode

La Géométrie des idées détermine la distinction manquante ; Primo Revisited combine les défauts réellement nécessaires ; Energy Revisited neutralise les variations parasites relatives à une fonction ; la phonétique causale distingue naissance, transport, fermeture et manifestation ; la continuation sous gardes éprouve enfin l'effet obtenu. Les instruments conventionnels et hybrides sont conservés lorsqu'ils sont efficaces.

Les expériences valident des composants distincts, non une chaîne autonome intégrée. Le micro-test naturel a été réalisé sur CPU avec Qwen2.5-1.5B-Instruct ; la révision demandée est connue, mais le commit chargé n'est pas attesté indépendamment.

## Édition scientifique complète

Les quatre fichiers E18 sont identifiés par leur nom et leur empreinte dans [archives.sha256](archives.sha256). Obtenir ces fichiers auprès de l'auteur de l'édition E18. La procédure de rejeu complet figure dans [DATA.md](DATA.md). Les PDF et les grandes archives ne sont pas dupliqués dans ce dossier Git.

Aucune revendication de première mondiale, d'universalité ou de supériorité internationale. Les références IOI, DAS et RAVEL sont indiquées dans le [README anglais](README.md).
