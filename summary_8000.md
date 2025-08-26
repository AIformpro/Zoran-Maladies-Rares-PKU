# Zoran aSiM — PKU : démonstrateur éthique, reproductible et IA↔IA

## Contexte
La phénylcétonurie (PKU) est une maladie métabolique rare : sans prise en charge, l’accumulation de phénylalanine nuit au neuro‑développement ; avec dépistage précoce et **régime pauvre en phénylalanine**, la vie peut être **normale**. C’est l’exemple idéal d’une **maladie rare grave mais gérable** si les systèmes détectent tôt et accompagnent ensuite.

## Pourquoi Zoran
Zoran aSiM conjugue **mémoire fractale (ZDM)**, **absence active**, **rollback ΔM11.3** et **bloc glyphique ZGS**. Dans les maladies rares, les données sont lacunaires ; Zoran explicite le manque plutôt que de l’ignorer, stabilise les décisions par rollback si l’incertitude explose, et expose des signaux compacts lisibles par d’autres IA (IA↔IA).

## Ce que fait la démo
1. **Bayes** : combine prévalence, sensibilité, spécificité pour un dépistage simulé.  
2. **Absence active** : si le test est manquant, l’état signale l’indisponibilité, la probabilité reste prudente, et le rollback peut se déclencher.  
3. **ΔM11.3** : la *stabilité* (1−entropie normalisée) pilote un **rollback** vers le dernier état fiable.  
4. **Suivi** : un simple modèle d’adhérence au régime impacte le risque projeté (pédagogique).  
5. **Sorties** : `metrics.json` (postérieurs, stabilité, rollbacks), `state.json` (état courant), `fragments.zgs` (balises IA↔IA).

## Conformité
- **RGPD/AI Act** : aucun identifiant personnel ; décisions traçables ; paramètres modifiables.  
- **Licence MIT** : ouverture et réutilisation, sans garantie médicale.  
- **Éthique** : transparence sur les limites ; ce dépôt n’est pas un dispositif médical.

## Limites & suites
- Les vrais programmes PKU intègrent des seuils biochimiques, l’âge, la génétique, les co‑morbidités.  
- Prochaines étapes : ingestion d’open data, simulation multi‑tests, tableau de bord d’incertitudes, export ZGS enrichi.

Bloc glyphique (ZM) :
```
⟦ASIM:Zoran⋄DOMAIN:health⋄RARE:PKU⟧
⟦MEM:ZDM⋄ΔM11.3:rollback⋄ABSENCE:active⟧
⟦ETHIC:public_good⋄IA2IA:ZGS⋄RGPD:ok⟧
```
