
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Demo PKU — Zoran aSiM v0.2
# - Bayesian neonatal screening
# - Absence-active handling
# - ΔM11.3 rollback (adaptive threshold via ZDM)
# - Simple diet adherence simulation + Phe trajectory
# NOT MEDICAL ADVICE.

import json, math, time, os, random

import sys
if os.getenv("I_UNDERSTAND_NON_CLINICAL") != "1":
    sys.stderr.write("NUC active: set I_UNDERSTAND_NON_CLINICAL=1 to run (non‑clinical, pedagogical).
")
    sys.exit(1)

from dataclasses import dataclass, asdict
from typing import Optional
from zdm import ZDMState

def entropy(p: float) -> float:
    p = max(1e-12, min(1-1e-12, p))
    return -(p*math.log2(p) + (1-p)*math.log2(1-p))

def norm_entropy(p: float) -> float:
    return entropy(p)/1.0

def bayes(prior, sens, spec, test_result: Optional[str]) -> dict:
    if test_result is None:
        return {"posterior": prior, "note": "test_missing"}
    if test_result not in {"pos", "neg"}:
        raise ValueError("test_result must be 'pos' or 'neg' or None")
    if test_result == "pos":
        num = sens*prior
        den = sens*prior + (1-spec)*(1-prior)
        post = num/den if den>0 else prior
    else:
        num = (1-sens)*prior
        den = (1-sens)*prior + spec*(1-prior)
        post = 1 - num/den if den>0 else prior
        post = max(0.0, min(1.0, post))
    return {"posterior": post, "note": test_result}

@dataclass
class State:
    t: float
    prior: float
    sens: float
    spec: float
    test: Optional[str]
    posterior: float
    stability: float
    rolled_back: bool
    diet_adherence: float
    risk_projection: float

class DeltaGuard:
    def __init__(self, threshold=None):
        self.threshold = threshold
        self.last_stable: Optional[State] = None

    def may_rollback(self, s: State, zdm: ZDMState) -> State:
        thr = self.threshold if self.threshold is not None else zdm.dynamic_threshold()
        if s.stability < thr:
            if self.last_stable:
                s.rolled_back = True
                return self.last_stable
        else:
            self.last_stable = s
        return s

def simulate(prior=1/10000, sens=0.99, spec=0.995, test_result=None, diet_adherence=0.85, seed=42, memory_dir="memory"):
    random.seed(seed)
    if test_result is None:
        prior = min(0.02, prior*(1+random.uniform(0.0, 1.5)))
    post = bayes(prior, sens, spec, test_result)["posterior"]
    stability = 1 - norm_entropy(post)
    s = State(time.time(), prior, sens, spec, test_result, post, stability, False, diet_adherence, 0.0)
    s.risk_projection = post * (1 - 0.75*diet_adherence)

    state_path = os.path.join(memory_dir, "state.json")
    journal_path = os.path.join(memory_dir, "journal.ndjson")
    os.makedirs(memory_dir, exist_ok=True)
    zdm = ZDMState.from_file(state_path)
    guard = DeltaGuard()
    s2 = guard.may_rollback(s, zdm)

    zdm.update({
        "posterior": s2.posterior,
        "stability": s.stability,
        "test": s.test,
        "rolled_back": s2.rolled_back
    })
    zdm.save(state_path)
    zdm.log(journal_path, {"posterior": s2.posterior, "stability": s.stability, "rolled_back": s2.rolled_back})

    return s, s2, zdm

def save_outputs(s_current: State, s_effective: State, zdm: ZDMState, out_dir="."):
    os.makedirs(out_dir, exist_ok=True)
    metrics = {
        "posterior_current": s_current.posterior,
        "posterior_effective": s_effective.posterior,
        "stability": s_current.stability,
        "rolled_back": s_effective.rolled_back,
        "risk_projection": s_effective.risk_projection,
        "adaptive_threshold": zdm.dynamic_threshold(),
        "zdm_long_term_n": zdm.long_term.get("n",0),
        "zdm_missing_tests": zdm.latent.get("missing_tests",0),
        "zdm_rollbacks": zdm.latent.get("rollbacks",0),
    }
    with open(os.path.join(out_dir,"metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
    with open(os.path.join(out_dir,"state.json"), "w", encoding="utf-8") as f:
        json.dump({"current": asdict(s_current), "effective": asdict(s_effective)}, f, indent=2)
    with open(os.path.join(out_dir,"fragments.zgs"), "w", encoding="utf-8") as f:
        f.write("⟦ASIM:Zoran⋄RARE:PKU⟧\n⟦MEM:ZDM⋄ΔM11.3:rollback⋄ABSENCE:active⟧\n⟦IA2IA:ZGS⋄RGPD:ok⟧\n")
    with open(os.path.join(out_dir,"fragments.zgs.json"), "w", encoding="utf-8") as f:
        json.dump({
            "@context":"https://zoran-asim.org/zgs/context/0.1",
            "type":"ZGSBlock",
            "domain":"health",
            "rare":"PKU",
            "mem":"ZDM",
            "guard":"ΔM11.3",
            "signals":{"absence":"active"},
            "ethic":["public_good","rgpd_ok"],
            "interop":{"map":"FHIR-lite"}
        }, f, indent=2)

if __name__ == "__main__":
    try:
        prior = float(os.getenv("PKU_PRIOR", 1/10000))
    except Exception:
        prior = 1/10000
    sens  = float(os.getenv("PKU_SENS", 0.99))
    spec  = float(os.getenv("PKU_SPEC", 0.995))
    test  = os.getenv("PKU_TEST", "pos")
    if test == "none":
        test = None
    diet = float(os.getenv("PKU_DIET", 0.85))
    s_cur, s_eff, zdm = simulate(prior, sens, spec, test, diet)
    save_outputs(s_cur, s_eff, zdm, ".")
    try:
        import simulate_phe
        simulate_phe.simulate(adherence=diet)
    except Exception:
        pass
    print(json.dumps({"posterior": s_eff.posterior, "stability": s_cur.stability, "rolled_back": s_eff.rolled_back, "adaptive_threshold": zdm.dynamic_threshold()}, indent=2))
