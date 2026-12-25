# Voix off : Exercice 4 · Exponentiation modulaire rapide

Durée : 3 min 11 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 4 de fhe-cli : l'exponentiation modulaire rapide.
- **0:07** On quitte le chiffrement classique pour les briques mathématiques du chiffrement homomorphe.
- **0:14** La première : calculer une puissance modulo un nombre. Paillier et RSA reposent dessus, avec des exposants de plusieurs centaines de chiffres.
- **0:24** Calculer d'abord la puissance entière est impossible en pratique : le nombre intermédiaire serait gigantesque.
- **0:32** L'énoncé donne l'algorithme : on lit l'exposant bit par bit, et on réduit modulo mod à chaque étape.
- **0:40** On lance les vérifications : quatre, toutes en échec pour l'instant.
- **0:45** Le résultat part de 1, l'élément neutre de la multiplication. Un exposant nul donnera donc directement 1.
- **0:53** On réduit aussi la base modulo mod, pour ne manipuler que des nombres petits.
- **0:59** L'idée : tout exposant est une somme de puissances de 2. 13, c'est 8 plus 4 plus 1.
- **1:05** Il suffit donc d'élever la base au carré à chaque tour, et de ne garder que les puissances utiles.
- **1:13** exp & 1 lit le dernier bit de l'exposant. S'il vaut 1, on multiplie le résultat par la base.
- **1:20** La division entière par 2 passe ensuite au bit suivant.
- **1:24** Une seule vérification sur quatre, celle de l'exposant nul, où la boucle ne tourne pas.
- **1:31** Notre erreur est dans l'ordre : on met la base au carré avant de l'utiliser. Au premier tour, on multiplie donc déjà par le carré de la base.
- **1:41** Toutes les puissances sont décalées d'un cran : on calcule la puissance avec un exposant doublé.
- **1:48** On déplace la mise au carré après la multiplication, comme dans l'énoncé.
- **1:54** Vérifions avec 4 puissance 13 modulo 497. Les bits de 13, en partant de la droite, sont 1, 0, 1, 1.
- **2:01** On multiplie au premier, au troisième et au quatrième tour. Le résultat passe de 4 à 30, puis à 445.
- **2:09** Quatre tours pour un exposant de 13. Pour un exposant d'un milliard, il n'en faudrait qu'une trentaine.
- **2:16** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:22** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:27** L'exercice est résolu, et la solution de référence est débloquée.
- **2:32** La solution de référence est identique : multiplier si le bit vaut 1, mettre au carré, passer au bit suivant.
- **2:41** En résumé : le résultat part de 1, on multiplie quand le bit vaut 1, puis on met la base au carré, en réduisant modulo mod à chaque étape.
- **2:51** Cette fonction est au cœur du chiffrement de Paillier, où l'exposant dépasse 2000 bits.
- **2:57** Le nombre de tours dépend du nombre de bits de l'exposant, pas de sa valeur : c'est ce qui rend le calcul faisable.
- **3:06** Dans l'exercice 5, on ajoute la deuxième brique : l'inverse modulaire.
