# 🎓 Calculateur de MGP - UY1

Ce programme Python permet de calculer la **Moyenne Générale Pondérée (MGP)** ainsi que la moyenne sur 20 pour un ou plusieurs étudiants. Il utilise le système de notation officiel de l'Université de Yaoundé I.

## 📋 Description

Le script automatise le calcul complexe de la MGP en demandant à l'utilisateur de saisir les mentions (A, B+, C, etc.) et les coefficients des matières. Il convertit ensuite ces mentions en points (Grade Points) selon le barème de l'UY1.

### Barème utilisé (Correspondance Côte-Points) :
| Côte | Points (GP) |
| :--- | :--- |
| **A** | 4.00 |
| **A-** | 3.70 |
| **B+** | 3.30 |
| **B** | 3.00 |
| **B-** | 2.70 |
| **C+** | 2.30 |
| **C** | 2.00 |
| **C-** | 1.70 |
| **D+** | 1.30 |
| **D** | 1.00 |

## 🚀 Fonctionnalités

* **Multi-étudiants :** Calculez la MGP pour toute une liste d'étudiants en une seule exécution.
* **Gestion des coefficients :** Prise en compte du poids de chaque matière.
* **Double affichage :** Résultat de la MGP sur 4.00 et équivalent sur 20.
* **Validation simple :** Empêche la saisie de nombres négatifs pour le nombre d'étudiants ou de matières.

## 🛠️ Installation et Utilisation

1.  **Prérequis :** Avoir [Python](https://www.python.org/) installé sur votre machine.
2.  **Téléchargement :** Clonez le dépôt sur votre machine locale.
3.  **Exécution :** Ouvrez un terminal ou une invite de commande depuis le  dépôt, puis lancez :
    ```bash
    python mgp.py
    ```

## 📖 Exemple d'utilisation

Lors du lancement, le programme vous guidera :
1. Entrez le nombre d'étudiants.
2. Entrez le nombre de matières total.
3. Pour chaque matière, renseignez :
    * L'intitulé (ex: *INF111*)
    * Le coefficient (ex: *4*)
    * La mention obtenue (ex: *B+*)

## 🧮 Formule mathématique

La MGP est obtenue par la moyenne pondérée des points :

$$MGP = \frac{\sum (\text{Points} \times \text{Coefficient})}{\sum \text{Coefficients}}$$

