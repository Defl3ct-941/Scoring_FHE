# Voix off : Exercice 3 · Chiffrement authentifié avec Fernet

Durée : 2 min 58 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 3 de fhe-cli : le chiffrement authentifié avec Fernet.
- **0:07** Dans l'exercice 2, on pouvait manipuler un chiffré sans la clé. Ici, c'est l'inverse : toute falsification doit être détectée.
- **0:16** Fernet combine deux outils : AES cache le contenu, et un code d'authentification, le HMAC, prouve qu'il n'a pas changé.
- **0:25** Trois fonctions à écrire : chiffrer, déchiffrer, puis falsifier un octet et vérifier que c'est détecté.
- **0:33** On lance les vérifications : trois, toutes en échec pour l'instant.
- **0:38** Fernet chiffre des octets. On convertit donc la chaîne avec encode avant de chiffrer.
- **0:45** Au retour, on déchiffre, puis decode redonne une chaîne de caractères.
- **0:50** Avec une mauvaise clé, la bibliothèque lève d'elle-même une exception. Il n'y a rien à ajouter.
- **0:57** Pour falsifier, on inverse tous les bits du premier octet, avec un XOR.
- **1:03** Puis on tente de déchiffrer. Si ça marche, la falsification est passée inaperçue : on renvoie False.
- **1:10** Si l'exception InvalidToken est levée, elle est détectée : on renvoie True.
- **1:16** Deux sur trois. L'erreur est une TypeError : en Python, un objet de type bytes ne peut pas être modifié.
- **1:24** Bon réflexe au passage : comme on n'attrape que InvalidToken, cette erreur de code reste visible. Un except trop large l'aurait fait passer pour une falsification détectée.
- **1:36** On copie donc le token dans un bytearray, qui est modifiable, on inverse le premier octet, et on reconvertit en bytes.
- **1:45** C'est cette copie falsifiée qu'on essaie de déchiffrer. Le token d'origine reste intact.
- **1:52** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **1:58** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:02** L'exercice est résolu, et la solution de référence est débloquée.
- **2:08** La solution de référence est la même : encode et decode autour de Fernet, puis la copie modifiable et le bloc try except.
- **2:17** En résumé : on convertit entre texte et octets, la bibliothèque refuse une mauvaise clé, et la falsification se teste sur une copie modifiable.
- **2:27** Une précision : ici, l'octet inversé rend le token illisible, il est donc rejeté dès la lecture. Quand la modification garde un format valide, c'est le HMAC qui l'arrête.
- **2:39** C'est une excellente propriété de sécurité. Mais elle interdit tout calcul sur le chiffré : le serveur devrait d'abord déchiffrer les données.
- **2:49** C'est ce verrou que lève le chiffrement homomorphe. À partir de l'exercice 4, on construit ses briques mathématiques.
