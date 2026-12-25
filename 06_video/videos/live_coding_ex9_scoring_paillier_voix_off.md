# Voix off : Exercice 9 · Un score bancaire sur données chiffrées

Durée : 3 min 01 s. Texte identique aux sous-titres, minuté.

- **0:00** Dans cette vidéo, on résout pas à pas l'exercice 9 de fhe-cli : un score bancaire calculé sur des données chiffrées.
- **0:08** C'est la synthèse du module Paillier, et le scénario de notre projet : calculer un score de crédit sans voir les données du client.
- **0:18** Le score est une somme pondérée : le revenu, l'endettement et les incidents ont chacun un poids, et on ajoute un biais.
- **0:26** L'énoncé donne cinq étapes. Tout l'outillage des exercices précédents est fourni : il reste à l'assembler.
- **0:34** On lance les vérifications : trois, toutes en échec. Chacune compare notre résultat au même score calculé en clair.
- **0:43** Étape 1 : on chiffre chaque donnée du client, avec un nouvel aléa à chaque fois.
- **0:49** Étape 2 : on multiplie chaque chiffré par son poids. Les poids du modèle sont connus en clair par le serveur.
- **0:57** À partir d'ici, le calcul ne manipule plus que des chiffrés.
- **1:02** On part du biais, puis on ajoute chaque terme avec notre addition sur les chiffrés.
- **1:08** Et on ne déchiffre qu'une seule fois, à la fin : uniquement le score.
- **1:13** Zéro sur trois, et des résultats sans rapport avec ceux attendus.
- **1:19** Le biais est un nombre en clair, mais notre addition attend deux chiffrés.
- **1:24** Python ne signale rien, car un chiffré est aussi un simple entier. C'est à nous de ne jamais mélanger clair et chiffré.
- **1:33** On chiffre donc le biais avant de commencer la somme : c'est l'étape 3 de l'énoncé.
- **1:39** L'aléa vaut 1, donc rien n'est vraiment caché. C'est acceptable ici, car le biais est public, mais il ne faudrait jamais le faire avec une donnée du client.
- **1:51** Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE ».
- **1:57** On supprime cette ligne pour déclarer l'exercice terminé.
- **2:01** L'exercice est résolu, et la solution de référence est débloquée.
- **2:07** La solution de référence est identique : chiffrer, pondérer, additionner à partir du biais chiffré, et déchiffrer une seule fois.
- **2:16** En résumé : le score calculé sur les chiffrés est exactement égal au score calculé en clair, même s'il est négatif.
- **2:25** Une nuance : les vérifications ne contrôlent que le résultat. Tout déchiffrer avant de calculer passerait aussi. C'est à nous de respecter la règle de l'énoncé.
- **2:36** Dans l'exercice, une seule fonction joue les deux rôles. Dans un vrai déploiement, la clé privée resterait chez le client.
- **2:45** Le serveur recevrait des chiffrés, calculerait, et renverrait un score chiffré, que seul le client pourrait lire.
- **2:54** Paillier ne traite que des entiers. Dans l'exercice 10, on passe aux nombres réels, avec CKKS.
