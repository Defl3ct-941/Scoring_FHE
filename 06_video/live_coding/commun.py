"""Socle commun des vidéos des exercices 2 à 10 (l'exercice 1 a son propre script).

Chaque exN.py décrit son scénario, puis appelle Exo.principal() :
    python ex2_xor.py                    -> ../videos/live_coding_ex2_xor_malleability.mp4 (+ .srt, + voix off .md)
    python ex2_xor.py --textes DOSSIER   -> 01.txt, 02.txt... à faire lire
    python ex2_xor.py --voix DOSSIER     -> version _voix.mp4, montée sur 01.wav, 02.wav...
    python ex2_xor.py --voix DOSSIER voix_ravin   -> même montage, version _voix_ravin.mp4

Les sorties de terminal viennent du vrai fhe-cli. Elles sont gardées dans sorties/exN.json, indexées par
l'état exact du fichier : un état modifié relance fhe-cli, un état connu se rejoue sans l'avoir installé.

Dans un sous-titre, {montré|prononcé} affiche « montré » et fait lire « prononcé ».
"""

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

from moteur import ICI, TERM_COLS, build, color_check_line

CLI = ICI.parents[1] / "03_cas_pratiques" / "fhe-exercices-cli"
MARQUEUR = "\n# I AM NOT DONE\n"
BALISE = re.compile(r"\{([^{}|]*)\|([^{}|]*)\}")

PARLE = [
    ("fhe-cli", "F H E C L I"), ("NotImplementedError", "Note Implémentède Error"),
    ("I AM NOT DONE", "aïe ame note donne"), ("CKKS", "C K K S"), ("FHE", "F H E"), ("XOR", "X or"),
    ("TenSEAL", "Tène Sil"), ("HMAC", "H Mac"), ("« ", ""), (" »", ""),
]


def montre(texte):
    return BALISE.sub(r"\1", texte)


def parle(texte):
    texte = BALISE.sub(r"\2", texte)
    for a, b in PARLE:
        texte = texte.replace(a, b)
    return texte


def remplace(texte, ancien, nouveau):
    """Remplacement unique : une ancre absente ou ambiguë est une erreur de scénario."""
    assert texte.count(ancien) == 1, f"{texte.count(ancien)} occurrence(s) de {ancien!r}"
    return texte.replace(ancien, nouveau)


class Exo:
    def __init__(self, n, nom, titre, suite):
        self.n, self.nom, self.titre, self.suite = n, nom, titre, suite
        self.fichier = f"exercises/{nom}.py"
        self.stub = (CLI / self.fichier).read_text(encoding="utf-8")
        self.scenes = []
        self.cache = ICI / "sorties" / f"ex{n}.json"
        self.sorties = json.loads(self.cache.read_text(encoding="utf-8")) if self.cache.exists() else {}
        self.ws = None

    # ------------------------------------------------------------- vrai fhe-cli
    def lance(self, commande, texte):
        cle = commande + ":" + hashlib.sha256(texte.encode()).hexdigest()[:16]
        if cle not in self.sorties:
            if self.ws is None:
                self.ws = Path(tempfile.mkdtemp()) / "ws"
                subprocess.run([sys.executable, "-m", "fhecli", "init", str(self.ws)], check=True, capture_output=True)
            (self.ws / self.fichier).write_text(texte, encoding="utf-8")
            sortie = subprocess.run([sys.executable, "-m", "fhecli", commande, f"ex{self.n}"], cwd=self.ws,
                                    capture_output=True, text=True, encoding="utf-8",
                                    env=dict(os.environ, NO_COLOR="1", PYTHONUTF8="1")).stdout
            self.sorties[cle] = sortie.replace(str(self.ws) + os.sep, "").rstrip("\n")
            self.cache.parent.mkdir(exist_ok=True)
            self.cache.write_text(json.dumps(self.sorties, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        return self.sorties[cle]

    # ------------------------------------------------------------- scènes
    def intro(self, phrase):
        self.scenes.append(dict(kind="slide", min=6, slide=dict(
            kicker="fhe-cli · Cas pratique · Live coding", title=f"Exercice {self.n}\n{self.titre}",
            subtitle="Comment et pourquoi la correction répond à l'énoncé, pas à pas\n"
                     "Scoring financier sur données chiffrées (FHE) · ESGI FYC 2026-2027"),
            captions=[phrase]))

    def lire(self, ancre, focus, panneau, captions, texte=None):
        """Montre le fichier, calé sur la ligne qui contient `ancre`."""
        texte = texte or self.stub
        assert ancre in texte, ancre
        self.scenes.append(dict(kind="editor", step=(1, "Lire l'énoncé"), file=self.fichier, text=texte,
                                cursor=texte.index(ancre), top=999, focus=focus, panel=panneau, captions=captions))

    def code(self, k, nom, etats, focus, panneau, captions, haut):
        """Tape les `etats` successifs ; `haut` : texte de la ligne à garder en haut de l'écran."""
        ligne = etats[0][:etats[0].index(haut)].count("\n")
        self.scenes.append(dict(kind="editor", step=(k, nom), file=self.fichier, edits=etats, focus=focus,
                                top=ligne, panel=panneau, captions=captions))

    def terminal(self, k, nom, texte, attendu, panneau, captions, commande="check"):
        """Lance fhe-cli sur `texte` ; chaque élément d'`attendu` doit figurer dans la vraie sortie."""
        sortie = self.lance(commande, texte)
        for a in [attendu] if isinstance(attendu, str) else attendu:
            assert a in sortie, f"attendu {a!r} dans :\n{sortie}"
        lignes = []
        for ln in sortie.split("\n"):  # une ligne trop longue passe à la suivante, comme dans un terminal
            [(couleur, debut), *fin] = color_check_line(ln)
            if len(ln) <= TERM_COLS:
                lignes.append([(couleur, debut), *fin])
            else:
                lignes += [[(couleur, bout)] for bout in textwrap.wrap(ln, TERM_COLS)]
        self.scenes.append(dict(kind="terminal", step=(k, nom), cmd=f"fhe-cli {commande} ex{self.n}",
                                output=lignes, panel=panneau, captions=captions))

    def fin(self, k, texte, n_verifs, comparaison, panneau_ref):
        """Marqueur retiré, exercice résolu, comparaison avec la solution de référence."""
        self.terminal(k, "Valider l'exercice", texte, [f"{n_verifs}/{n_verifs} ", "à retirer"],
                      (f"{n_verifs}/{n_verifs}", ["Toutes les vérifications passent.",
                                                  "Il reste la ligne « # I AM NOT DONE » : c'est vous qui déclarez "
                                                  "l'exercice terminé."]),
                      ["Toutes les vérifications passent. Il reste à retirer la ligne « I AM NOT DONE »."])
        final = remplace(texte, MARQUEUR, "")
        assert final.split('"""')[1] == self.stub.split('"""')[1], "l'énoncé ne doit pas être modifié"
        self.scenes.append(dict(kind="editor", step=(k, "Valider l'exercice"), text=texte, file=self.fichier,
                                cursor=texte.index(MARQUEUR) + 1, edits=[final], delay=1.2, focus=[], top=999,
                                panel=("Fin de l'exercice", ["On retire le marqueur : l'exercice est déclaré terminé.",
                                                             "La solution de référence se débloque."]),
                                captions=["On supprime cette ligne pour déclarer l'exercice terminé."]))
        self.terminal(k, "Valider l'exercice", final, f"{n_verifs}/{n_verifs} vérifications réussies : résolu.",
                      ("Résolu", [f"{n_verifs}/{n_verifs} et marqueur retiré : l'exercice est résolu.",
                                  f"fhe-cli solution ex{self.n} affiche maintenant la solution de référence."]),
                      ["L'exercice est résolu, et la solution de référence est débloquée."])
        self.terminal(k, "Comparer avec la référence", final, "Solution de référence", panneau_ref, comparaison,
                      commande="solution")

    def recap(self, lignes, captions):
        self.scenes.append(dict(kind="slide", min=6, slide=dict(
            kicker="Récapitulatif", title="Chaque vérification a sa ligne", rows=lignes), captions=captions))

    def ouverture(self, titre, texte, captions):
        self.scenes.append(dict(kind="slide", min=6, slide=dict(
            kicker="Et le chiffrement homomorphe ?", title=titre, subtitle=texte + "\n" + self.suite),
            captions=captions))

    # ------------------------------------------------------------- sortie
    def principal(self):
        option, dossier, suffixe = (sys.argv[1:] + [None, None, "voix"][len(sys.argv) - 1:])[:3]
        bruts = [c for sc in self.scenes for c in sc["captions"]]
        if option == "--textes":
            Path(dossier).mkdir(parents=True, exist_ok=True)
            for i, c in enumerate(bruts, 1):
                (Path(dossier) / f"{i:02d}.txt").write_text(parle(c) + "\n", encoding="utf-8")
            return
        total_etapes = max(sc["step"][0] for sc in self.scenes if "step" in sc)
        for sc in self.scenes:
            sc["captions"] = [montre(c) for c in sc["captions"]]
            if "step" in sc:
                sc["step"] = f"Étape {sc['step'][0]}/{total_etapes} · {sc['step'][1]}"
        sortie = ICI.parent / "videos" / f"live_coding_{self.nom}.mp4"
        if option == "--voix":
            sortie = sortie.with_name(f"{sortie.stem}_{suffixe}.mp4")
        total, subs = build(self.scenes, f"Exercice {self.n} · {self.titre}", sortie, voix=dossier)
        if option != "--voix":
            lignes = [f"# Voix off : Exercice {self.n} · {self.titre}\n",
                      f"Durée : {int(total) // 60} min {int(total) % 60:02d} s. Texte identique aux sous-titres, minuté.\n"]
            lignes += [f"- **{int(a) // 60}:{int(a) % 60:02d}** {c}" for a, _, c in subs]
            sortie.with_name(sortie.stem + "_voix_off.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
        print(f"{sortie.name} : {int(total) // 60} min {int(total) % 60:02d} s, {len(subs)} phrases")
