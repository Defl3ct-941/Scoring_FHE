# Voix off : Exercice 5 · PGCD étendu et inverse modulaire

Durée : 2 min 59 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 5 de fhe-cli : le PGCD étendu et l'inverse modulaire.
- **0:07** Pour déchiffrer, Paillier a besoin de diviser modulo n. Or, modulo un nombre, on ne divise pas : on multiplie par un inverse.
- **0:16** L'inverse de a est le nombre x tel que a fois x donne 1 modulo mod.
- **0:22** Il n'existe que si a et mod n'ont aucun diviseur commun, à part 1.
- **0:27** On l'obtient avec l'algorithme d'Euclide étendu. En plus du PGCD, il calcule deux coefficients, x et y, dits de Bézout.
- **0:35** On lance les vérifications : quatre, toutes en échec pour l'instant.
- **0:41** Cas d'arrêt : si b vaut zéro, le PGCD est a, avec les coefficients 1 et 0.
- **0:47** Sinon, on applique Euclide : le PGCD de a et b est celui de b et du reste de a par b.
- **0:53** L'appel récursif donne les coefficients pour ce couple plus petit. Il faut les ramener à a et b.
- **1:01** On remplace le reste par a moins le quotient fois b, et on regroupe. Le coefficient de a devient y1, celui de b devient x1 moins le quotient fois y1.
- **1:11** Exemple : 35 et 15 donnent 5, avec 1 et moins 2. En effet, 35 moins 30 font 5.
- **1:17** Si le PGCD vaut 1, on a a fois x, plus mod fois y, égal à 1.
- **1:22** Modulo mod, le second terme disparaît. Il reste a fois x égal à 1 : x est l'inverse cherché.
- **1:29** x peut être négatif. Le modulo final le ramène dans le bon intervalle : pour 17 modulo 5, moins 2 devient 3.
- **1:37** Trois sur quatre. La dernière vérification demande l'inverse de 6 modulo 9, qui n'existe pas.
- **1:44** Leur PGCD vaut 3. Les multiples de 6 modulo 9 donnent 0, 3 ou 6, jamais 1.
- **1:50** Notre code renvoie quand même un nombre, sans prévenir. C'est le pire type d'erreur : le calcul continue, avec un résultat faux.
- **1:59** Le PGCD est déjà calculé : s'il est différent de 1, on lève une ValueError, avec un message qui dit pourquoi.
- **2:07** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:13** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:18** L'exercice est résolu, et la solution de référence est débloquée.
- **2:23** La solution de référence est identique : la récursion d'Euclide, le contrôle du PGCD, puis le modulo final.
- **2:31** En résumé : Euclide étendu fournit l'inverse, à condition que le PGCD soit égal à 1.
- **2:38** Une remarque : aucune vérification n'exige que le résultat soit positif. C'est l'énoncé qui le demande, d'où le modulo final.
- **2:47** Avec la puissance modulaire et l'inverse modulaire, on a tout le nécessaire pour construire Paillier.
- **2:54** On commence dans l'exercice 6, avec la génération des clés.
