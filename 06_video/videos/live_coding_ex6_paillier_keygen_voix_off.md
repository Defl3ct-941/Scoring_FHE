# Voix off : Exercice 6 · Générer des clés Paillier

Durée : 2 min 59 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 6 de fhe-cli : générer une paire de clés Paillier.
- **0:07** Le chiffrement de Paillier date de 1999. Sa force : on peut additionner deux messages chiffrés sans les déchiffrer.
- **0:15** C'est ce qu'il faut pour un score de crédit, qui est une somme pondérée.
- **0:21** On part de deux nombres premiers, p et q. L'énoncé donne les formules des deux clés.
- **0:27** La clé publique sert à chiffrer, la clé privée à déchiffrer.
- **0:32** On lance les vérifications : trois, toutes en échec pour l'instant.
- **0:38** On commence par la clé publique. n est le produit des deux nombres premiers.
- **0:44** Le multiplier est facile. Retrouver p et q à partir de n est réputé très difficile quand n est grand : la sécurité en dépend.
- **0:53** g vaut n plus 1, le choix le plus simple. Et on garde n au carré, car les calculs sur les chiffrés se font modulo n au carré.
- **1:02** Pour tester tout de suite, on renvoie provisoirement une clé privée vide.
- **1:08** La clé publique est validée. Les deux autres vérifications cherchent lam et mu, qui n'existent pas encore : c'est attendu.
- **1:16** Avancer par petites étapes permet de savoir tout de suite d'où vient une erreur.
- **1:23** Côté privé, lam est le produit de p moins 1 par q moins 1 : c'est l'indicatrice d'Euler de n.
- **1:30** Pour la calculer, il faut connaître p et q. C'est pour cela que ces deux nombres doivent rester secrets.
- **1:37** mu est l'inverse de lam modulo n. On réutilise directement la fonction de l'exercice 5.
- **1:44** Il servira à annuler le facteur lam qui apparaît pendant le déchiffrement.
- **1:50** Exemple avec 61 et 53 : n vaut 3233, lam vaut 3120, et mu vaut 2718.
- **1:55** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **2:01** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:06** L'exercice est résolu, et la solution de référence est débloquée.
- **2:11** La solution de référence est identique : les quatre formules de l'énoncé, puis les deux dictionnaires.
- **2:19** En résumé : n, g et n au carré sont publics. lam et mu, qui dépendent de p et q, restent secrets.
- **2:26** L'article d'origine utilise le plus petit commun multiple à la place de ce produit. Avec g égal à n plus 1, le déchiffrement donne le même résultat.
- **2:37** Dans notre scénario de scoring, le client garde la clé privée. Le serveur ne reçoit que la clé publique et des données chiffrées.
- **2:46** Attention, les nombres premiers de l'exercice sont minuscules. En pratique, n fait au moins 2048 bits.
- **2:54** Dans l'exercice 7, on utilise ces clés pour chiffrer et déchiffrer.
