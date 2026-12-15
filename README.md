# Kakuro – Aide-mémoire

---

## Introduction

Pour jouer au kakuro, il faut décomposer les nombres en chiffres non identiques. Les mêmes calculs reviennent sans cesse. Si, comme moi, vous préférez vous concentrer sur la logique en observant les _patterns_, alors créer un tableau des combinaisons possibles devient indispensable.

Malheureusement, l'écrire à la main s'avère fastidieux et incertain. Comment être sûr de ne pas s'être trompé, ni d'avoir oublié quelque chose ? C'est la raison d'être de ce projet : deux scripts Python – deux algorithmes différents – produisent chacun le tableau des combinaisons possibles. En croisant les deux tableaux, on vérifie qu'il n'y a pas d'erreur.

Puis, si tout est correct, on peut exporter le tableau en CSV (dossier [output/](./output/)). Le dossier [docs/](./docs/) contient une proposition de livret pour l'impression et pour l'écran.

---

## Fichiers

| Fichier               | Rôle                                          |
| :-------------------- | :-------------------------------------------- |
| `itertools_solver.py` | Algorithme basé sur `itertools.combinations`  |
| `odometer_solver.py`  | Algorithme par comptage odomètre              |
| `csv_exporter.py`     | Formatage pour l'export                       |
| `verified_export.py`  | Cross-check des deux tableaux + export en CSV |
| `constants.py`        | Constantes partagées                          |
| `output/`             | Contient le fichier CSV généré                |
| `docs/`               | PDF (écran & impression)                      |

---

## Utilisation

Lancez la commande `python verified_export.py` pour générer le fichier CSV.

---

## Rappel des règles du kakuro

Le kakuro est un jeu de logique numérique similaire aux mots fléchés. En tête de colonnes et de lignes se trouvent des sommes à retrouver en les décomposant en chiffres de 1 à 9. Aucun chiffre ne peut apparaître deux fois dans une même ligne ou une même colonne, à l'instar du sudoku.

### Exemple

|    ⬛    | ⬇ 11 | ⬇ 17 |
| :------: | :--: | :--: |
| **➡ 12** |      |  8   |
| **➡ 16** |      |  9   |

Nous savons que 16 ne peut pas correspondre à 8+8, car les doublons sont interdits. Par ailleurs, 17 ne peut être obtenu que par 8+9. Le 8 ne pouvant pas figurer dans la ligne 16, c'est le 9 qui prend sa place. Il ne reste plus qu'à compléter le raisonnement.

|    ⬛    | ⬇ 11 | ⬇ 17 |
| :------: | :--: | :--: |
| **➡ 12** |  4   |  8   |
| **➡ 16** |  7   |  9   |

---

## Contribuer

Si vous repérez une erreur ou avez une suggestion de mise en forme,
ouvrez une [issue](../../issues).
