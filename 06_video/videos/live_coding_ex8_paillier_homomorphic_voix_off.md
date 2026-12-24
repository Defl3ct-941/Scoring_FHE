# Voix off : Exercice 8 · Calculer sur des chiffrés

Durée : 3 min 06 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 8 de fhe-cli : calculer sur des données chiffrées avec Paillier.
- **0:08** C'est le cœur du sujet : faire des calculs sur des nombres chiffrés, sans jamais les déchiffrer.
- **0:15** Deux opérations : additionner deux chiffrés, et multiplier un chiffré par un nombre en clair.
- **0:22** Avec elles, on peut déjà calculer une somme pondérée, donc un score linéaire.
- **0:28** L'énoncé donne les propriétés. On va surtout comprendre pourquoi elles fonctionnent.
- **0:34** On lance les vérifications : cinq, toutes en échec pour l'instant.
- **0:40** Pour additionner deux messages, le premier réflexe serait d'additionner les deux chiffrés. Essayons.
- **0:48** Ça ne marche pas : le chiffré de 3 plus le chiffré de 5 ne donne pas 8, mais un nombre sans rapport.
- **0:55** La vérification de commutativité passe quand même : l'ordre ne change rien, même quand le résultat est faux. Un seul test au vert ne prouve donc pas que le code est juste.
- **1:07** Il faut multiplier les chiffrés. Regardons pourquoi.
- **1:12** En développant, on obtient 1, plus a plus b fois n, plus un terme en n au carré. Modulo n au carré, ce dernier terme disparaît.
- **1:21** Les masques aléatoires se combinent en un nouveau masque. Le résultat est donc un vrai chiffré de a plus b.
- **1:29** Multiplier les chiffrés revient à additionner les messages.
- **1:34** Multiplier par k, c'est additionner k fois. On multiplie donc le chiffré par lui-même k fois : c'est une puissance.
- **1:42** Si k est négatif, on passe par l'inverse modulaire du chiffré, qui est un chiffré de moins a.
- **1:49** On l'élève ensuite à la puissance moins k, qui est positive. On retrouve ainsi les briques des exercices 4 et 5.
- **1:57** Les poids négatifs sont indispensables : dans un score, l'endettement fait baisser la note.
- **2:04** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:10** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:15** L'exercice est résolu, et la solution de référence est débloquée.
- **2:20** La solution de référence est identique : un produit pour l'addition, une puissance pour la multiplication, et l'inverse pour les nombres négatifs.
- **2:31** En résumé : le produit des chiffrés additionne les messages, et la puissance les multiplie par un nombre connu.
- **2:39** La dernière vérification combine les deux : une somme pondérée, avec des poids négatifs, calculée entièrement sur des chiffrés.
- **2:48** Paillier a une limite : il ne sait pas multiplier deux messages chiffrés entre eux. On dit qu'il est partiellement homomorphe.
- **2:58** Pour un score linéaire, où les poids sont connus du serveur, c'est suffisant. On le vérifie dans l'exercice 9.
