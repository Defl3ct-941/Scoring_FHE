# Voix off : Exercice 2 · XOR et malléabilité

Durée : 3 min 25 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 2 de fhe-cli : le XOR, et ce qu'on appelle la malléabilité.
- **0:08** Le XOR combine deux octets bit à bit. Sa propriété clé : appliquer deux fois la même clé redonne le message.
- **0:16** Chiffrer et déchiffrer sont donc la même opération.
- **0:20** C'est aussi ce qui le rend dangereux quand on réutilise une clé. L'exercice va nous le faire démontrer.
- **0:27** Trois fonctions à écrire : xor_bytes, xor_encrypt, et reveal_xor_of_plaintexts, qui joue le rôle de l'attaquant.
- **0:36** On lance d'abord les vérifications : quatre, toutes en échec, puisque rien n'est encore écrit.
- **0:43** On commence par la brique de base. zip parcourt les deux suites en parallèle, octet par octet.
- **0:50** Le chapeau de Python fait le XOR de deux octets : un bit du résultat vaut 1 quand les deux bits sont différents.
- **0:58** Deux octets identiques donnent donc zéro. Retenez ce point : c'est lui qui permettra l'attaque.
- **1:05** Pour chiffrer, première idée : le XOR du message avec la clé, tout simplement.
- **1:11** Pour l'attaque, on fait le XOR des deux chiffrés. La clé est présente dans les deux, donc elle s'annule.
- **1:19** Il reste le XOR des deux messages en clair, obtenu sans jamais connaître la clé. Une seule ligne suffit.
- **1:27** Deux vérifications sur quatre. L'attaque fonctionne, mais l'aller-retour et la répétition de la clé échouent.
- **1:35** La cause : zip s'arrête à la fin de la suite la plus courte. Avec une clé de 6 octets, un message de 11 octets est coupé.
- **1:44** L'énoncé demandait bien de répéter la clé pour couvrir tout le message.
- **1:49** On répète la clé. La division entière, plus un, garantit assez de répétitions, quelle que soit la longueur.
- **1:57** Puis on coupe exactement à la longueur du message.
- **2:01** Exemple avec la clé « ab » et un message de 4 octets : trois répétitions, coupées à 4 octets.
- **2:08** Dernier détail : avec une clé vide, on diviserait par zéro. On préfère lever une erreur claire.
- **2:15** Aucune vérification ne teste ce cas, mais c'est une bonne habitude, et la solution de référence le fait aussi.
- **2:23** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:30** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:34** L'exercice est résolu, et la solution de référence est débloquée.
- **2:40** La solution de référence est la même : le XOR avec zip, la clé répétée puis coupée, et l'attaque en une ligne.
- **2:48** En résumé : le XOR est son propre inverse, la clé doit couvrir tout le message, et une clé réutilisée s'annule quand on combine deux chiffrés.
- **2:58** Un chiffré qu'on peut manipuler sans la clé est dit malléable. Ici, cette propriété est une faille.
- **3:05** Le chiffrement homomorphe la rend volontaire : on choisit les opérations permises sur les chiffrés, et la sécurité repose sur des problèmes mathématiques réputés difficiles.
- **3:18** Dans l'exercice 3, on verra l'approche inverse : un chiffrement qui refuse toute modification.
