# Voix off : Exercice 10 · Bonus : CKKS avec TenSEAL

Durée : 2 min 56 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 10 de fhe-cli, le bonus : un premier calcul avec CKKS et TenSEAL.
- **0:08** Paillier ne traite que des entiers. Un vrai score utilise des nombres à virgule : revenus, ratios, poids décimaux.
- **0:16** CKKS chiffre des vecteurs de nombres réels, et sait les additionner et les multiplier sans les déchiffrer.
- **0:24** Une seule fonction à écrire, en trois étapes : chiffrer, calculer, déchiffrer.
- **0:30** Le contexte est fourni. Il fixe la taille des polynômes, le budget de calcul, et la précision des nombres réels.
- **0:38** Les clés de Galois permettent de décaler les cases d'un vecteur chiffré. Le produit scalaire en a besoin pour additionner les cases entre elles.
- **0:49** On lance les vérifications : deux, en échec pour l'instant. Elles tolèrent un écart d'un millième, car CKKS est approximatif.
- **0:58** Étape 1 : toutes les valeurs du client tiennent dans un seul vecteur chiffré. Avec Paillier, il fallait un chiffré par valeur.
- **1:07** Étape 2 : dot multiplie chaque case par son poids, puis additionne le tout, sans rien déchiffrer.
- **1:14** Sur le premier profil, on attend moins 29 virgule 5.
- **1:19** Étape 3 : on déchiffre le résultat et on le renvoie.
- **1:23** Zéro sur deux, avec une TypeError : on essaie de soustraire un nombre à une liste.
- **1:29** CKKS travaille sur des vecteurs. Même quand il n'y a qu'un seul résultat, decrypt renvoie une liste.
- **1:37** On prend donc le premier élément, comme le précisait l'énoncé.
- **1:42** Le résultat n'est pas exactement moins 29 virgule 5, mais il en est très proche. CKKS ajoute un petit bruit, nécessaire à la sécurité.
- **1:52** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **1:58** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:02** L'exercice est résolu, et la solution de référence est débloquée.
- **2:08** La solution de référence est identique : chiffrer le vecteur, produit scalaire, déchiffrer le premier élément.
- **2:16** En résumé, trois lignes suffisent : la bibliothèque fait le travail, mais c'est bien un calcul sur des données chiffrées.
- **2:25** Comme dans l'exercice 9, une seule fonction joue le client et le serveur. Dans la démo du projet, le client garde la clé secrète et n'envoie qu'un contexte public.
- **2:36** De César à CKKS, chaque exercice a apporté une brique : l'arithmétique modulaire, les puissances, les inverses, puis le calcul sur des chiffrés.
- **2:47** Vous avez maintenant tout le chemin, du simple décalage de lettres au score de crédit calculé sur des données chiffrées. Bravo !
