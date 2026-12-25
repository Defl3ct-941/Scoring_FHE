# Voix off : Exercice 7 · Chiffrer et déchiffrer avec Paillier

Durée : 2 min 58 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 7 de fhe-cli : chiffrer et déchiffrer avec Paillier.
- **0:07** Les clés de l'exercice 6 sont prêtes. On chiffre maintenant un nombre entier, puis on le retrouve.
- **0:14** Le chiffrement utilise un nombre aléatoire, r. Grâce à lui, le même message donne un chiffré différent à chaque fois.
- **0:23** Autre point important : un score peut être négatif. Par convention, les valeurs au-dessus de n sur 2 représentent des nombres négatifs.
- **0:33** On lance les vérifications : trois, toutes en échec pour l'instant.
- **0:38** On ramène d'abord le message entre zéro et n moins 1.
- **0:43** 1 plus m fois n porte le message. C'est g puissance m, modulo n au carré, mais sans calculer de puissance : c'est l'intérêt d'avoir choisi g égal à n plus 1.
- **0:54** On multiplie par r puissance n : c'est le masque aléatoire qui cache le message.
- **1:00** On utilise le pow de Python, qui fait le même calcul que notre fonction de l'exercice 4.
- **1:07** Pour déchiffrer, on élève le chiffré à la puissance lam. L'aléa disparaît : sa contribution devient égale à 1.
- **1:15** Il reste 1 plus m fois lam fois n. La fonction L enlève le 1 et divise par n.
- **1:21** On obtient m fois lam. On multiplie par mu, son inverse, et on retrouve m.
- **1:27** Deux sur trois. On attendait moins 5, on obtient 1 022 112.
- **1:31** Le calcul est pourtant juste : modulo n, moins 5 et n moins 5 sont le même nombre.
- **1:38** Il manque la convention de l'énoncé pour lire les nombres négatifs.
- **1:43** Si m dépasse la moitié de n, on retire n, et on retrouve le nombre négatif.
- **1:49** Cela fixe une limite : les valeurs manipulées doivent rester entre moins n sur 2 et n sur 2. Avec un vrai n de 2048 bits, on a largement la place.
- **1:59** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:05** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:10** L'exercice est résolu, et la solution de référence est débloquée.
- **2:15** La solution de référence est identique : la formule de chiffrement, celle de déchiffrement, et la correction du signe.
- **2:24** En résumé : le message est caché par un masque aléatoire, la clé privée retire ce masque, et une convention permet de lire les nombres négatifs.
- **2:34** L'aléa est essentiel : sans lui, deux clients avec le même revenu auraient le même chiffré, et cela se verrait.
- **2:43** Regardez où se trouve le message : dans l'exposant de g. Or, multiplier deux puissances, c'est additionner leurs exposants.
- **2:52** C'est toute l'idée du chiffrement homomorphe de Paillier, et le sujet de l'exercice 8.
