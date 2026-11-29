# Aggio Labs — identité visuelle

Logos et bannières d'Aggio Labs, en PNG et en SVG.

## Structure

```
logo/
  avec-fond/      complet, labs, symbole — bleu sur blanc et blanc sur bleu
  transparent/    complet, labs, symbole — bleu ou blanc, recadrés au plus près
bannieres/
  complet/        bannières avec le logo « aggio LABS »
    avec-fond/    1500 × 500, fond bleu
    transparent/  bleu ou blanc, recadrées au plus près
  labs/           mêmes bannières avec le logo « Labs »
    avec-fond/
    transparent/
police/           Space Grotesk (Regular, SemiBold) + licence OFL
```

Chaque dossier contient trois formats :

| Dossier      | Format                                                        |
|--------------|---------------------------------------------------------------|
| `png/`       | image matricielle (2× pour les versions avec fond, haute résolution pour les transparentes) |
| `svg/`       | vectoriel, texte converti en tracés — aucune police requise   |
| `svg-texte/` | vectoriel, texte modifiable — nécessite la police Space Grotesk |

## Bannières

- `banniere_*` : logo à gauche, slogan à droite
- `banniere-centree_*` : logo en haut, slogan en dessous
- `*-open-source_*` : avec la phrase « Ensemble, on repousse les frontières. » / « Together, we push the boundaries. »
- `_fr` / `_en` : langue du slogan

Slogans : « Des outils pour un monde en mouvement. » / « Tools for a world in motion. »

## Couleurs

| Nom   | Hex       |
|-------|-----------|
| Bleu  | `#0B3FA8` |
| Blanc | `#FFFFFF` |
| Bleu pâle (texte secondaire sur fond bleu) | `#C9D4EE` |

## Notes

- Dans les versions **avec fond**, le croisement du ruban est découpé par la couleur du fond. Pour un autre fond, utiliser les versions **transparentes**, où le croisement est un vrai vide.
- Les versions blanches transparentes paraissent vides sur un fond blanc ; elles sont faites pour un fond foncé.
- Police : Space Grotesk, SIL Open Font License 1.1 (`police/OFL.txt`).
