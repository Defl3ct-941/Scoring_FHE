"""Live coding de l'exercice 10 (CKKS avec TenSEAL). Voir commun.py pour l'usage."""

from commun import Exo, remplace

e = Exo(10, "ex10_ckks_bonus", "Bonus : CKKS avec TenSEAL", "Vous avez terminé les dix exercices de fhe-cli.")

FIN = "    # TODO: implémentez les 3 étapes décrites dans l'énoncé\n    raise NotImplementedError"
s_vec = remplace(e.stub, FIN, "    enc_vector = ts.ckks_vector(context, values)")
s_dot = remplace(s_vec, "enc_vector = ts.ckks_vector(context, values)",
                 "enc_vector = ts.ckks_vector(context, values)\n    enc_result = enc_vector.dot(weights)")
s_faux = remplace(s_dot, "enc_result = enc_vector.dot(weights)",
                  "enc_result = enc_vector.dot(weights)\n    return enc_result.decrypt()")
s_ok = remplace(s_faux, "enc_result.decrypt()", "enc_result.decrypt()[0]")
assert abs(1500 * 0.005 - 30 * 0.9 - 10 + 29.5) < 1e-9  # exemple affiché

ENONCE = ("Ce que demande l'énoncé", [
    "encrypted_dot_product(context, values, weights), en trois étapes :",
    "1. Chiffrer values dans un vecteur CKKS.",
    "2. Faire le produit scalaire avec les poids en clair.",
    "3. Déchiffrer et renvoyer le premier élément.",
    "make_context est fournie, avec les paramètres de la démo."])

e.intro("Dans cette vidéo, on résout pas à pas l'exercice 10 de fhe-cli, le bonus : un premier calcul "
        "avec CKKS et TenSEAL.")
e.lire('"""', ["Paillier n'additionne", "CKKS chiffre des vecteurs"], ENONCE, [
    "Paillier ne traite que des entiers. Un vrai score utilise des nombres à virgule : revenus, ratios, "
    "poids décimaux.",
    "CKKS chiffre des vecteurs de nombres réels, et sait les additionner et les multiplier sans les déchiffrer."])
e.lire("À implémenter", ["1. Chiffrer", "2. Produit", "3. Déchiffrer"], ENONCE, [
    "Une seule fonction à écrire, en trois étapes : chiffrer, calculer, déchiffrer."])
e.lire("def make_context", ["poly_modulus_degree", "coeff_mod_bit_sizes", "galois", "global_scale"], (
    "Le contexte, déjà fourni", [
        "poly_modulus_degree : la taille des polynômes, liée à la sécurité et au nombre de valeurs par vecteur.",
        "coeff_mod_bit_sizes : le budget de calcul disponible.",
        "Clés de Galois : elles permettent de décaler les cases d'un vecteur chiffré.",
        "global_scale : la précision des nombres réels."]), [
    "Le contexte est fourni. Il fixe la taille des polynômes, le budget de calcul, et la précision des nombres réels.",
    "Les clés de {Galois|Galoua} permettent de décaler les cases d'un vecteur chiffré. "
    "Le produit scalaire en a besoin pour additionner les cases entre elles."])
e.terminal(2, "Lancer les vérifications", e.stub, "0/2", ("Partir des vérifications", [
    "2 vérifications : le produit scalaire chiffré, comparé au calcul en clair, sur deux profils.",
    "L'écart toléré est de 0,001, car CKKS est approximatif.",
    "Pour l'instant : 0/2."]), [
    "On lance les vérifications : deux, en échec pour l'instant. "
    "Elles tolèrent un écart d'un millième, car CKKS est approximatif."])
e.code(3, "Chiffrer et calculer", [s_vec, s_dot], ["enc_vector", "enc_result"], ("Un vecteur, un seul chiffré", [
    "ts.ckks_vector chiffre toutes les valeurs dans un seul chiffré.",
    "dot multiplie case par case par les poids en clair, puis additionne le tout.",
    "`1500 *  0.005 =   7.5\n  30 * -0.9   = -27\n   1 * -10    = -10\nsomme         = -29.5`"]), [
    "Étape 1 : toutes les valeurs du client tiennent dans un seul vecteur chiffré. Avec Paillier, "
    "il fallait un chiffré par valeur.",
    "Étape 2 : {dot|dote} multiplie chaque case par son poids, puis additionne le tout, sans rien déchiffrer.",
    "Sur le premier profil, on attend moins 29 virgule 5."],
    "def make_context")
e.code(4, "Déchiffrer", [s_faux], ["decrypt()"], ("Récupérer le score", [
    "decrypt() utilise la clé secrète, contenue ici dans le contexte.",
    "On renvoie directement ce qu'il produit."]), [
    "Étape 3 : on déchiffre le résultat et on le renvoie."],
    "def make_context")
e.terminal(5, "Repérer l'erreur", s_faux, ["0/2", "TypeError"], ("Une liste, pas un nombre", [
    "CKKS travaille sur des vecteurs : decrypt() renvoie toujours une liste.",
    "Après un produit scalaire, elle contient une seule valeur.",
    "`[-29.50000...]  et non  -29.5`",
    "On ne peut pas soustraire un nombre à une liste : TypeError."]), [
    "Zéro sur deux, avec une {TypeError|taïpe error} : on essaie de soustraire un nombre à une liste.",
    "CKKS travaille sur des vecteurs. Même quand il n'y a qu'un seul résultat, {decrypt|dicripte} renvoie une liste."])
e.code(6, "Prendre le premier élément", [s_ok], ["decrypt()[0]"], ("L'étape 3 au complet", [
    "[0] prend le premier et seul élément de la liste.",
    "Le résultat est très proche de -29,5, sans être exactement égal.",
    "CKKS ajoute un petit bruit : c'est ce qui assure la sécurité, et cela limite la précision."]), [
    "On prend donc le premier élément, comme le précisait l'énoncé.",
    "Le résultat n'est pas exactement moins 29 virgule 5, mais il en est très proche. "
    "CKKS ajoute un petit bruit, nécessaire à la sécurité."],
    "def make_context")
e.fin(7, s_ok, 2, [
    "La solution de référence est identique : chiffrer le vecteur, produit scalaire, déchiffrer le premier élément."],
    ("Même code", ["Mêmes trois lignes.", "Même contexte, fourni par l'énoncé.",
                   "Seules différences : les docstrings, gardées de l'énoncé."]))
e.recap([
    ("matches plaintext dot product", "ckks_vector, dot, puis decrypt()[0]"),
    ("matches plaintext dot product other values", "le même code, avec un autre profil"),
], ["En résumé, trois lignes suffisent : la bibliothèque fait le travail, "
    "mais c'est bien un calcul sur des données chiffrées.",
    "Comme dans l'exercice 9, une seule fonction joue le client et le serveur. Dans la démo du projet, "
    "le client garde la clé secrète et n'envoie qu'un contexte public."])
e.ouverture("De César au scoring chiffré",
            "Arithmétique modulaire, puissances, inverses, Paillier, puis CKKS :\n"
            "chaque exercice a apporté une brique du scoring sur données chiffrées.", [
    "De César à CKKS, chaque exercice a apporté une brique : l'arithmétique modulaire, les puissances, les inverses, "
    "puis le calcul sur des chiffrés.",
    "Vous avez maintenant tout le chemin, du simple décalage de lettres au score de crédit calculé "
    "sur des données chiffrées. Bravo !"])

if __name__ == "__main__":
    e.principal()
