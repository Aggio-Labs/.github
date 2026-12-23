# Aggio Labs — identité visuelle

Logos et bannières d'Aggio Labs, en PNG et en SVG.

## Structure

```text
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

| Dossier | Format |
| --- | --- |
| `png/` | image matricielle (2× pour les versions avec fond, haute résolution pour les transparentes) |
| `svg/` | vectoriel, texte converti en tracés — aucune police requise |
| `svg-texte/` | vectoriel, texte modifiable — nécessite la police Space Grotesk |

## Bannières

- `banniere_*` : logo à gauche, slogan à droite
- `banniere-centree_*` : logo en haut, slogan en dessous
- `*-open-source_*` : avec la phrase « Ensemble, on repousse les frontières. » /
  « Together, we push the boundaries. »
- `_fr` / `_en` : langue du slogan

Slogans : « Des outils pour un monde en mouvement. » / « Tools for a world in
motion. »

## Couleurs

| Nom | Hex |
| --- | --- |
| Bleu | `#0B3FA8` |
| Blanc | `#FFFFFF` |
| Bleu pâle (texte secondaire sur fond bleu) | `#C9D4EE` |

Les couleurs de chaque application web (Bandolo, Trama, Ordito) sont dans la
convention [Web Design](../../conventions/WebDesign.md).

## Notes

- Dans les versions **avec fond**, le croisement du ruban est découpé par la
  couleur du fond. Pour un autre fond, utiliser les versions **transparentes**,
  où le croisement est un vrai vide.
- Les versions blanches transparentes paraissent vides sur un fond blanc ; elles
  sont faites pour un fond foncé.
- Police : Space Grotesk, SIL Open Font License 1.1 (`police/OFL.txt`).

## Produits

Les logos et bannières des produits d'Aggio Labs, dans
`produits/<produit>/svg` : transparents, texte converti en tracés, une version
pour fond clair (`_clair`) et une pour fond sombre (`_sombre`).

- **AggioCad** (`produits/aggiocad`) : le logo officiel (le « ag » du symbole en
  ruban de papier rouge plié en facettes) et la bannière en anglais (« Plugin
  .NET AutoCAD ») et en français (« Extension .NET AutoCAD »), en rouge.
- **Ordito** (`produits/ordito`) : une planète dans son anneau, tracée comme
  la petite icône d'Ordito, et la bannière en anglais (« Drawing and BIM, with
  Git and AI ») et en français (« Dessin et BIM, avec Git et IA »), en orange.

Ces fichiers sont dessinés par `produits/build.py` (`pip install fonttools
uharfbuzz`, puis `python assets/brand/produits/build.py`), jamais à la main : on
change le script et on le relance. Un nouveau produit (l'Assistant, le plug-in
Revit) est une entrée de plus dans `PRODUCTS` : son mot, sa marque, ses couleurs
et ses textes.

| Couleur AggioCad | Fond clair | Fond sombre |
| --- | --- | --- |
| Face | `#C4161C` | `#E8383F` |
| Face ombrée | `#8C0E13` | `#B0161D` |
| Face éclairée | `#E0373D` | `#FF6A6F` |
| Texte | `#C4161C` | `#F2545B` |

| Couleur Ordito | Fond clair | Fond sombre |
| --- | --- | --- |
| Trait et texte | `#D9622B` | `#F0875A` |
