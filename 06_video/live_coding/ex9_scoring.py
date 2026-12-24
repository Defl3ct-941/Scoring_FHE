"""Live coding de l'exercice 9 (score bancaire chiffré avec Paillier). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(9, "ex9_scoring_paillier", "Un score bancaire sur données chiffrées",
        "Prochain exercice : ex10, le bonus CKKS avec TenSEAL.")

FIN = "    # TODO: suivez les 5 étapes décrites dans l'énoncé\n    raise NotImplementedError"
s_ch = remplace(e.stub, FIN, '    ciphertexts = [encrypt(pub, x, _random_r(pub["n"])) for x in features]')
s_poids = remplace(s_ch, "for x in features]", "for x in features]\n"
                   "    terms = [mul_by_scalar(pub, c, w) for c, w in zip(ciphertexts, weights)]")
s_faux = remplace(s_poids, "zip(ciphertexts, weights)]", "zip(ciphertexts, weights)]\n\n    total = bias\n"
                  "    for t in terms:\n        total = add_encrypted(pub, total, t)\n\n    return decrypt(pub, priv, total)")
s_ok = remplace(s_faux, "total = bias", "total = encrypt(pub, bias, 1)")
assert 50 + 5 * 1500 - 9 * 30 - 10 * 1 == 7270 and 50 - 5 * 1500 - 9 * 60 - 10 * 5 == -8040  # exemples affichés

ENONCE = ("Ce que demande l'énoncé", [
    "`score = bias + somme(w * x)`",
    "1. Chiffrer chaque donnée.",
    "2. Multiplier chaque chiffré par son poids.",
    "3. Partir d'un chiffré du biais.",
    "4. Additionner tous les termes.",
    "5. Déchiffrer uniquement le total."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 9 de fhe-cli : un score bancaire calculé "
        "sur des données chiffrées.")
e.lire('"""', ["score = bias", "déchiffrée, seul", "troisième état"], ENONCE, [
    "C'est la synthèse du module Paillier, et le scénario de notre projet : calculer un score de crédit "
    "sans voir les données du client.",
    "Le score est une somme pondérée : le revenu, l'endettement et les incidents ont chacun un poids, "
    "et on ajoute un biais."])
e.lire("À implémenter", ["1. Chiffrer", "2. Pour", "3. Partir", "4. Additionner", "5. Déchiffrer"], ENONCE, [
    "L'énoncé donne cinq étapes. Tout l'outillage des exercices précédents est fourni : il reste à l'assembler."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/3", ("Partir des vérifications", [
    "3 vérifications : deux profils de clients, puis un score final négatif.",
    "Chacune compare le résultat au même calcul fait en clair.",
    "Pour l'instant : 0/3."]), [
    "On lance les vérifications : trois, toutes en échec. "
    "Chacune compare notre résultat au même score calculé en clair."])
e.code(3, "Chiffrer et pondérer", [s_ch, s_poids], ["ciphertexts =", "terms ="], ("Côté client, puis serveur", [
    "Client : chaque donnée est chiffrée avec son propre aléa.",
    "Serveur : chaque chiffré est multiplié par son poids, connu en clair.",
    "À partir d'ici, on ne manipule plus que des chiffrés."]), [
    "Étape 1 : on chiffre chaque donnée du client, avec un nouvel aléa à chaque fois.",
    "Étape 2 : on multiplie chaque chiffré par son poids. Les poids du modèle sont connus en clair par le serveur.",
    "À partir d'ici, le calcul ne manipule plus que des chiffrés."],
    "def encrypted_score")
e.code(4, "Additionner et déchiffrer", [s_faux], ["total", "for t in"], ("Accumuler les termes", [
    "Le total part du biais.",
    "On ajoute chaque terme avec add_encrypted.",
    "Un seul déchiffrement, à la toute fin : celui du score."]), [
    "On part du biais, puis on ajoute chaque terme avec notre addition sur les chiffrés.",
    "Et on ne déchiffre qu'une seule fois, à la fin : uniquement le score."],
    "def encrypted_score")
e.terminal(5, "Repérer l'erreur", s_faux, ["0/3"], ("Mélanger clair et chiffré", [
    "total = bias est un nombre en clair.",
    "add_encrypted attend deux chiffrés : elle multiplie, elle n'additionne pas.",
    "On a donc multiplié un chiffré par 50, au lieu d'ajouter 50 au score.",
    "Aucune exception : seul le résultat est faux."]), [
    "Zéro sur trois, et des résultats sans rapport avec ceux attendus.",
    "Le biais est un nombre en clair, mais notre addition attend deux chiffrés.",
    "Python ne signale rien, car un chiffré est aussi un simple entier. "
    "C'est à nous de ne jamais mélanger clair et chiffré."])
e.code(6, "Chiffrer le biais", [s_ok], ["encrypt(pub, bias, 1)"], ("Étape 3 de l'énoncé", [
    "encrypt(pub, bias, 1) : un chiffré du biais, avec un aléa égal à 1.",
    "Avec r = 1, il n'y a pas de masque : n'importe qui peut retrouver le biais.",
    "C'est sans risque ici, car le biais est public. Il ne faut jamais le faire pour une donnée du client."]), [
    "On chiffre donc le biais avant de commencer la somme : c'est l'étape 3 de l'énoncé.",
    "L'aléa vaut 1, donc rien n'est vraiment caché. C'est acceptable ici, car le biais est public, "
    "mais il ne faudrait jamais le faire avec une donnée du client."],
    "def encrypted_score")
e.fin(7, s_ok, 3, [
    "La solution de référence est identique : chiffrer, pondérer, additionner à partir du biais chiffré, "
    "et déchiffrer une seule fois."],
    ("Même code", ["Mêmes cinq étapes, dans le même ordre.", "Un seul appel à decrypt, à la fin.",
                   "Seules différences : nos docstrings, gardées de l'énoncé."]))
e.recap([
    ("matches plaintext computation", "50 + 5*1500 - 9*30 - 10*1 = 7270"),
    ("matches plaintext computation other profile", "les mêmes étapes, avec d'autres données"),
    ("handles negative final score", "50 - 5*1500 - 9*60 - 10*5 = -8040"),
], ["En résumé : le score calculé sur les chiffrés est exactement égal au score calculé en clair, même s'il est négatif.",
    "Une nuance : les vérifications ne contrôlent que le résultat. Tout déchiffrer avant de calculer passerait aussi. "
    "C'est à nous de respecter la règle de l'énoncé."])
e.ouverture("Du scénario au déploiement",
            "Ici, une seule fonction joue le client et le serveur.\n"
            "En vrai, la clé privée reste chez le client :\n"
            "le serveur calcule sur des chiffrés et renvoie un résultat chiffré.", [
    "Dans l'exercice, une seule fonction joue les deux rôles. Dans un vrai déploiement, "
    "la clé privée resterait chez le client.",
    "Le serveur recevrait des chiffrés, calculerait, et renverrait un score chiffré, "
    "que seul le client pourrait lire.",
    "Paillier ne traite que des entiers. Dans l'exercice 10, on passe aux nombres réels, avec CKKS."])

if __name__ == "__main__":
    e.principal()
