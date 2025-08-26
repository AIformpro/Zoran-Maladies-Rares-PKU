# Zoran-Maladies-Rares-PKU (Demo)

> **AVERTISSEMENT** : Dépôt démonstratif, **non médical**. Ne remplace pas un avis, diagnostic ou traitement. 

Ce dépôt illustre comment **Zoran aSiM** traite une maladie rare **facilement gérable** si détectée : la **phénylcétonurie (PKU)**.  
Focus : **dépistage bayésien**, **mémoire fractale (ZDM)**, **absence active**, **rollback ΔM11.3**, **bloc ZGS IA↔IA**.

## 🚀 Démarrer
```bash
python3 main.py
```
Sorties : `metrics.json`, `state.json`, `fragments.zgs` (bloc glyphique), et logs console.

## 🧪 Principe de la démo
- **Prior** (prévalence) par défaut : 1/10 000 (modifiable).
- **Test néonatal** simulé (sens=0.99, spéc=0.995).
- **Bayes** → probabilité a posteriori de PKU.
- **Absence active** : si le test est **manquant**, le modèle explicite l’incertitude (trace dans `state.json`).
- **ΔM11.3** : si la *stabilité* (1−entropie normalisée) < seuil, on **rollback** au dernier état stable.
- **Suivi diététique** simulé : adhérence au régime → réduction du risque de dégradation.

## 📂 Fichiers
- `main.py` : simulation + sauvegarde des métriques/états.
- `meta/project.yaml` : métadonnées (licence MIT, contact).
- `meta/descriptors/summary_150.txt` / `summary_350.txt` / `summary_8000.md`.
- `fragments.zgs` : bloc glyphique IA↔IA (ZGS).

## ⚖️ Éthique & Conformité
- **RGPD/AI Act** : pas de données personnelles ; code **reproductible** (stdlib).
- **EthicChain** : journal d’état minimal + rollback traçable.
- **MIT** : usage libre, **pas** de garantie médicale.

## 🧭 Roadmap courte
- Import registre public PKU (open data) → RAG conforme.
- Génération de **données synthétiques** contrôlées.
- Tableau de bord des **incertitudes** (ΔM11.3).

**Contact** : tabary01@gmail.com


---

## 🆕 v0.2 — Objections résolues
- **ZDM visible** : ajout de `zdm.py` (mémoire fractale minimale), `memory/state.json`, `memory/journal.ndjson`.
- **ΔM11.3 adaptatif** : seuil dynamique dérivé des statistiques de stabilité (moyenne/écart-type long-terme).
- **PKU physiologie (pédagogique)** : `simulate_phe.py` simule la trajectoire de phénylalanine et génère un graphique.
- **Interop IA↔IA** : `fragments.zgs.json` (+ `zgs.schema.json`) pour une version JSON interopérable (mappage FHIR-lite).
- **Conformité** : ajout de `LICENSE` (MIT) et tests basiques (`tests/test_bayes.py`).

### Exécution rapide
```bash
python3 main.py               # génère metrics/state + ZGS (+ Phe CSV/PNG)
python3 simulate_phe.py       # (optionnel) regénère le graphe pédagogique
pytest -q                     # si pytest installé, lance les tests
```


---

## 🛡️ Non‑Use Covenant (NUC) & Image
- **Interdiction d’usage clinique** (diagnostic, prescription, suivi). Pédagogie uniquement.
- **Opt‑in requis** : `I_UNDERSTAND_NON_CLINICAL=1`.
- **Watermark** sur tous les visuels.
- **Image** : `assets/pku_cover.png` (libre d’usage sous MIT, hors finalité clinique).

### Exécution avec garde NUC
```bash
I_UNDERSTAND_NON_CLINICAL=1 python3 main.py
```
