"""Live coding de l'exercice 1 (chiffrement de César) de fhe-cli.

Les sorties de terminal ne sont pas écrites à la main : le script lance le vrai
`fhe-cli check ex1` sur chaque état du fichier (fhe-cli doit être installé :
pip install fhe-cli, ou pip install ../../03_cas_pratiques/fhe-exercices-cli).

    python ex1_cesar.py   ->  ../videos/live_coding_ex1_cesar.mp4 (+ .srt, + script de voix off .md)
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from moteur import ICI, build, color_check_line

EXO = ICI.parents[1] / "03_cas_pratiques" / "fhe-exercices-cli" / "exercises" / "ex1_cesar.py"
SORTIE = ICI.parent / "videos" / "live_coding_ex1_cesar.mp4"
TITRE = "Exercice 1 · Le chiffrement de César"
FICHIER = "exercises/ex1_cesar.py"
N_ETAPES = 9

# ----------------------------------------------------------------- états du fichier
stub = EXO.read_text(encoding="utf-8")
H = [
    "def _shift_char(c: str, shift: int) -> str:\n",
    '    if c.islower():\n        base = ord("a")\n',
    '    elif c.isupper():\n        base = ord("A")\n',
    "    else:\n        return c\n",
    "    return chr(base + (ord(c) - base + shift) % 26)\n",
]
ANCRE = "def caesar_encrypt"


def with_helper(k, text=stub):
    return text.replace(ANCRE, "".join(H[:k]) + "\n\n" + ANCRE, 1)


TODO = "    # TODO: implémentez cette fonction\n    raise NotImplementedError"
s_helper = [with_helper(k) for k in range(1, 6)]
s_enc = s_helper[-1].replace(TODO, '    return "".join(_shift_char(c, shift) for c in text)', 1)
s_dec = s_enc.replace(TODO, "    return caesar_encrypt(text, -shift)", 1)
s_fix1 = s_dec.replace("    if c.islower()", '    if "a" <= c <= "z"')
s_fix2 = s_fix1.replace("elif c.isupper()", 'elif "A" <= c <= "Z"')
s_final = s_fix2.replace("\n# I AM NOT DONE\n", "\n", 1)


assert s_final.split('"""')[1] == stub.split('"""')[1], "l'énoncé ne doit pas être modifié"


# ----------------------------------------------------------------- vraies sorties de fhe-cli
def fhe_cli(*args):
    return [sys.executable, "-m", "fhecli", *args]


WS = Path(tempfile.mkdtemp()) / "ws"
subprocess.run(fhe_cli("init", str(WS)), check=True, capture_output=True)


def check(text):
    (WS / FICHIER).write_text(text, encoding="utf-8")
    env = dict(os.environ, NO_COLOR="1")
    out = subprocess.run(fhe_cli("check", "ex1"), cwd=WS, capture_output=True, text=True, env=env).stdout
    out = out.replace(str(WS) + os.sep, "").rstrip("\n").split("\n")
    return [color_check_line(ln) for ln in out]


def solution():
    out = subprocess.run(fhe_cli("solution", "ex1"), cwd=WS, capture_output=True, text=True,
                         env=dict(os.environ, NO_COLOR="1")).stdout.rstrip("\n").split("\n")
    return [color_check_line(ln) for ln in out]


out_stub, out_bug, out_marker, out_final = check(stub), check(s_dec), check(s_fix2), check(s_final)
out_solution = solution()
# Garde-fous : la vidéo raconte ce que fhe-cli affiche vraiment.
flat = lambda o: "\n".join("".join(p for _, p in ln) for ln in o)  # noqa: E731
assert "0/7" in flat(out_stub) and "5/7" in flat(out_bug), flat(out_bug)
assert "'dbgh' == 'dbgé'" in flat(out_bug) and "à retirer" in flat(out_marker)
assert "7/7 vérifications réussies : résolu." in flat(out_final)
assert "def _shift_char" in flat(out_solution)


def etape(k, nom):
    return f"Étape {k}/{N_ETAPES} · {nom}"


# ----------------------------------------------------------------- scénario
ENONCE = ("Ce que demande l'énoncé", [
    "Écrire caesar_encrypt(text, shift) et caesar_decrypt(text, shift).",
    "Chaque lettre est décalée de shift positions, en bouclant après Z : une addition modulo 26.",
    "Les lettres gardent leur casse.",
    "Tout le reste (espaces, ponctuation, chiffres, lettres accentuées) est recopié tel quel.",
    "shift peut être négatif ou dépasser 26.",
    '`caesar_encrypt("Hello, World!", 3)\n== "Khoor, Zruog!"`'])

scenes = [
    dict(kind="slide", min=7, slide=dict(
        kicker="fhe-cli · Cas pratique · Live coding",
        title="Exercice 1\nLe chiffrement de César",
        subtitle="Comment et pourquoi la correction répond à l'énoncé, pas à pas\nScoring financier sur données chiffrées (FHE) · ESGI FYC 2026-2027"),
        captions=["Dans cette vidéo, on résout pas à pas l'exercice 1 de fhe-cli, le chiffrement de César, "
                  "en justifiant chaque ligne de la correction par l'énoncé."]),

    dict(kind="editor", step=etape(1, "Lire l'énoncé"), file=FICHIER, text=stub, cursor=0,
         focus=["- caesar_", "addition"], panel=ENONCE,
         captions=[
             "Voici le fichier de l'exercice. L'énoncé demande deux fonctions : caesar_encrypt et caesar_decrypt.",
             "César décale chaque lettre de shift positions dans l'alphabet, en revenant à A après Z : "
             "c'est une addition modulo 26.",
             "Pourquoi commencer par César ? Parce que l'arithmétique modulaire est à la base de Paillier et de CKKS, "
             "les schémas étudiés ensuite.",
         ]),

    dict(kind="editor", step=etape(1, "Lire l'énoncé"), text=stub, cursor=stub.index("Règles :"),
         focus=["- Les lettres minuscules", "- Tout ce qui", "- `shift` peut"], panel=ENONCE,
         captions=[
             "Trois règles s'ajoutent : chaque lettre garde sa casse, tout ce qui n'est pas une lettre de A à Z "
             "est recopié sans modification, et shift peut être négatif ou dépasser 26.",
         ]),

    dict(kind="editor", step=etape(1, "Lire l'énoncé"), text=stub, cursor=stub.index("# I AM NOT DONE"),
         focus=["I AM NOT DONE", "raise NotImplementedError"], panel=ENONCE,
         captions=[
             "Sous l'énoncé, les deux fonctions à compléter. La ligne « I AM NOT DONE » indique à fhe-cli "
             "que l'exercice est en cours. On la retirera à la fin.",
         ]),

    dict(kind="terminal", step=etape(2, "Lancer les vérifications"), cmd="fhe-cli check ex1", output=out_stub,
         panel=("Partir des vérifications", [
             "fhe-cli lance 7 vérifications cachées, une par exigence de l'énoncé.",
             "Pour l'instant, les deux fonctions lèvent NotImplementedError : 0/7.",
             "Objectif : les faire passer toutes."]),
         captions=[
             "Avant d'écrire du code, on lance les vérifications avec fhe-cli check ex1.",
             "Sept vérifications, toutes en échec : les deux fonctions lèvent encore NotImplementedError.",
             "Leurs noms reprennent l'énoncé : vecteur connu, inverse, non-lettres, bouclage, décalages négatifs "
             "et grands, casse, lettres accentuées.",
         ]),

    dict(kind="editor", step=etape(3, "Découper le problème"), edits=[s_helper[0]], focus=["def _shift_char"],
         panel=("Une fonction par caractère", [
             "Chaque lettre est chiffrée indépendamment des autres.",
             "On isole donc le travail dans _shift_char(c, shift), qui décale un seul caractère.",
             "Les deux fonctions demandées n'auront plus qu'à l'appliquer au texte.",
             "Le tiret bas signale une fonction interne, hors de l'énoncé."]),
         captions=[
             "Le chiffrement de César agit lettre par lettre : le résultat pour une lettre ne dépend pas des autres.",
             "On crée donc une petite fonction auxiliaire, _shift_char, qui décale un seul caractère. "
             "Le tiret bas indique qu'elle est interne au module.",
         ]),

    dict(kind="editor", step=etape(4, "Repérer les lettres"), edits=s_helper[1:4], focus=["base =", "if c", "elif", "else", "return c"],
         panel=("Une base par casse", [
             "Pour ramener une lettre à une position de 0 à 25, on retire le code de la première lettre de sa casse.",
             '`ord("a") = 97    ord("A") = 65`',
             "Minuscule : base = ord(\"a\"). Majuscule : base = ord(\"A\"). La casse est donc conservée.",
             "Sinon, le caractère est renvoyé tel quel : c'est la règle des non-lettres."]),
         captions=[
             "Il faut d'abord savoir si c est une lettre, et dans quelle casse.",
             "Pour une minuscule, la base est le code de « a », 97. Pour une majuscule, celui de « A », 65.",
             "Garder une base par casse, c'est ce qui permet à une minuscule de rester minuscule, "
             "et à une majuscule de rester majuscule.",
             "Tout le reste, espaces, ponctuation, chiffres, est renvoyé sans modification. "
             "On écrit ici islower et isupper, la version la plus intuitive. On va voir que c'est un piège.",
         ]),

    dict(kind="editor", step=etape(5, "Décaler modulo 26"), edits=[s_helper[4]], focus=["% 26"],
         panel=("Le cœur : une addition modulo 26", [
             "`pos = ord(c) - base\nnew = (pos + shift) % 26\nchr(base + new)`",
             "x : 23 ; 23 + 3 = 26 ; 26 % 26 = 0, soit « a ». C'est le bouclage.",
             "En Python, n % 26 est toujours entre 0 et 25, même si n est négatif :",
             "`-1 % 26 == 25     29 % 26 == 3`",
             "Un décalage de -1 vaut donc un décalage de 25, et 29 vaut 3."]),
         captions=[
             "Le cœur du chiffrement tient en une ligne. ord(c) moins base donne la position de la lettre, de 0 à 25.",
             "On ajoute le décalage, puis on garde le reste de la division par 26 : après « z », on revient à « a ».",
             "Exemple : « x » est en position 23. 23 plus 3 font 26, et 26 modulo 26 donne 0 : la lettre « a ».",
             "En Python, le reste modulo 26 est toujours compris entre 0 et 25, même pour un nombre négatif : "
             "moins 1 modulo 26 donne 25.",
             "C'est pour cela qu'un décalage négatif ou supérieur à 26 fonctionne sans code supplémentaire.",
             "Enfin, on rajoute la base et chr retransforme la position en caractère.",
         ]),

    dict(kind="editor", step=etape(6, "Chiffrer, puis déchiffrer"), edits=[s_enc, s_dec],
         focus=["join", "-shift"],
         panel=("Deux lignes suffisent", [
             "caesar_encrypt applique _shift_char à chaque caractère et recolle le résultat avec join.",
             "Déchiffrer, c'est décaler dans l'autre sens : on réutilise caesar_encrypt avec -shift.",
             "`(x + k - k) mod 26 = x`",
             "-k est l'opposé de k pour l'addition modulo 26 : pas de logique dupliquée."]),
         captions=[
             "caesar_encrypt applique _shift_char à chaque caractère du texte, puis recolle le tout avec join.",
             "Pour déchiffrer, on décale dans l'autre sens. Plutôt que de recopier la logique, "
             "on appelle caesar_encrypt avec moins shift.",
             "C'est correct parce que x plus k moins k, modulo 26, redonne x : moins k annule k.",
         ]),

    dict(kind="terminal", step=etape(7, "Vérifier… et tomber dans le piège"), cmd="fhe-cli check ex1", output=out_bug,
         panel=("Pourquoi « é » devient « h »", [
             '`"é".islower()  ->  True`',
             "islower suit Unicode : « é » est une minuscule, donc traitée comme une lettre de a à z.",
             '`ord("é") = 233\n(233 - 97 + 1) % 26 = 7  ->  "h"`',
             "Or l'énoncé exige que les lettres accentuées restent inchangées.",
             "C'est l'avertissement en fin d'énoncé."]),
         captions=[
             "On relance les vérifications. Cinq sur sept : il reste deux échecs.",
             "Les deux concernent les caractères qui ne sont pas des lettres de A à Z : « café » est devenu « dbgh » "
             "au lieu de « dbgé ».",
             "La cause : islower renvoie True pour « é », qui est une minuscule au sens d'Unicode. "
             "Notre code l'a donc décalé comme une lettre ordinaire.",
             "C'est exactement le piège signalé à la fin de l'énoncé.",
         ]),

    dict(kind="editor", step=etape(8, "Corriger le test des lettres"), edits=[s_fix1, s_fix2], focus=['<= c <='],
         panel=("Une comparaison explicite", [
             '`"a" <= c <= "z"`',
             "Python compare les caractères par leur code : seuls les codes 97 à 122 passent, soit les 26 lettres.",
             "« é » (233), « à » (224) ou « ç » (231) tombent dans le else et sont recopiés.",
             "Même chose pour les majuscules avec \"A\" et \"Z\" (65 à 90)."]),
         captions=[
             "On remplace islower par une comparaison explicite : « a » inférieur ou égal à c, inférieur ou égal à « z ».",
             "Python compare les caractères par leur code : seules les 26 lettres de « a » à « z » passent ce test.",
             "« é », « à » ou « ç » ont un code plus grand : ils tombent dans le else et sont recopiés tels quels. "
             "Même correction pour les majuscules.",
         ]),

    dict(kind="terminal", step=etape(8, "Corriger le test des lettres"), cmd="fhe-cli check ex1", output=out_marker,
         panel=("7/7", [
             "Toutes les vérifications passent.",
             "fhe-cli rappelle qu'il reste la ligne « # I AM NOT DONE » : c'est vous qui déclarez l'exercice terminé."]),
         captions=[
             "Sept sur sept. fhe-cli nous rappelle qu'il reste à retirer la ligne « I AM NOT DONE ».",
         ]),

    dict(kind="editor", step=etape(9, "Valider l'exercice"), edits=[s_final], delay=0.6, focus=[],
         panel=("Fin de l'exercice", [
             "On retire le marqueur : l'exercice est déclaré terminé.",
             "La solution de référence se débloque."]),
         captions=["On supprime la ligne « I AM NOT DONE »."]),

    dict(kind="terminal", step=etape(9, "Valider l'exercice"), cmd="fhe-cli check ex1", output=out_final,
         panel=("Résolu", [
             "7/7 et marqueur retiré : l'exercice est résolu.",
             "La commande fhe-cli solution ex1 affiche maintenant la solution de référence."]),
         captions=["Cette fois, l'exercice est résolu, et la solution de référence est débloquée."]),

    dict(kind="terminal", step=etape(9, "Comparer avec la référence"), cmd="fhe-cli solution ex1", output=out_solution,
         panel=("Même code", [
             "La solution de référence a la même structure : _shift_char, la formule modulo 26, "
             "et caesar_decrypt qui appelle caesar_encrypt avec -shift.",
             "Seules différences : nos docstrings, gardées de l'énoncé."]),
         captions=[
             "Comparons avec la solution de référence : même fonction auxiliaire, même comparaison explicite, "
             "même formule modulo 26, même déchiffrement par moins shift.",
         ]),

    dict(kind="slide", min=6, slide=dict(
        kicker="Récapitulatif", title="Chaque vérification a sa ligne",
        rows=[
            ("known vector", "la formule modulo 26 et join"),
            ("decrypt is inverse", "caesar_encrypt(text, -shift)"),
            ("non letters untouched", "else: return c"),
            ("wraps around alphabet", "% 26 : après z, on revient à a"),
            ("negative and large shift", "% de Python, toujours entre 0 et 25"),
            ("case is preserved", 'une base par casse : ord("a") / ord("A")'),
            ("accented letters", 'comparaison explicite "a" <= c <= "z"'),
        ]),
        captions=[
            "En résumé, chaque vérification correspond à une ligne précise de la correction.",
            "Le vecteur connu valide la formule et join, l'inverse valide le déchiffrement par moins shift, "
            "et le modulo gère à la fois le bouclage et les décalages négatifs ou grands.",
            "La base par casse conserve la casse, et la comparaison explicite laisse intacts les caractères accentués.",
        ]),

    dict(kind="slide", min=6, slide=dict(
        kicker="Et le chiffrement homomorphe ?", title="De César à Paillier",
        subtitle="César n'est pas sûr : 26 décalages possibles, on les essaie tous en un instant.\n"
                 "Mais l'addition modulaire se retrouve dans Paillier :\n"
                 "multiplier deux chiffrés modulo n² donne un chiffré de la somme des clairs modulo n.\n"
                 "Prochain exercice : ex2, la malléabilité du XOR."),
        captions=[
            "Attention : César n'est pas un chiffrement sûr. Il n'existe que 26 décalages, on peut tous les essayer "
            "en un instant.",
            "Mais l'addition modulaire se retrouve dans Paillier, où elle se fait sur des données chiffrées : "
            "multiplier deux chiffrés donne un chiffré de la somme des messages.",
            "Rendez-vous dans l'exercice 2, sur la malléabilité du XOR.",
        ]),
]

# Prononciation : le texte lu diffère du sous-titre pour le code et les sigles.
PARLE = [
    ("fhe-cli check ex1", "F H E C L I, tchèque, exercice un"), ("fhe-cli", "F H E C L I"),
    ("caesar_encrypt", "césar encrypte"), ("caesar_decrypt", "césar décrypte"), ("_shift_char", "chifte car"),
    ("NotImplementedError", "Note Implémentède Error"), ("I AM NOT DONE", "aïe ame note donne"),
    ("islower", "iz lower"), ("isupper", "iz upper"), ("ord(c)", "ord de c"), ("shift", "chifte"),
    ("join", "djoïne"), ("CKKS", "C K K S"), ("XOR", "X or"), ("else", "elsse"),
    ("dbgh", "D B G H"), ("dbgé", "D B G é"), ("« ", ""), (" »", ""),
]


def parle(texte):
    for a, b in PARLE:
        texte = texte.replace(a, b)
    return texte


if __name__ == "__main__":
    # --textes DOSSIER : écrit 01.txt, 02.txt... à faire lire ; --voix DOSSIER : monte avec 01.wav, 02.wav...
    option, dossier = (sys.argv[1:] + [None, None])[:2]
    if option == "--textes":
        Path(dossier).mkdir(parents=True, exist_ok=True)
        for n, c in enumerate((c for sc in scenes for c in sc.get("captions", [])), 1):
            (Path(dossier) / f"{n:02d}.txt").write_text(parle(c) + "\n", encoding="utf-8")
        sys.exit()
    if option == "--voix":
        SORTIE = SORTIE.with_name(SORTIE.stem + "_voix.mp4")
        scenes[-1]["slide"]["subtitle"] += "\nVoix de synthèse, clonée avec l'accord du locuteur."
    total, subs = build(scenes, TITRE, SORTIE, voix=dossier)
    script = SORTIE.with_name(SORTIE.stem + "_voix_off.md")
    lignes = [f"# Voix off : {TITRE}\n", f"Durée : {int(total) // 60} min {int(total) % 60:02d} s. "
              "Texte identique aux sous-titres, minuté, pour enregistrer la voix off.\n"]
    for a, b, c in subs:
        lignes.append(f"- **{int(a) // 60}:{int(a) % 60:02d}** {c}")
    script.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{SORTIE} ({total:.0f} s), {SORTIE.with_suffix('.srt').name}, {script.name}")
