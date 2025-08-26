
# ZDM v0.2 — Minimal fractal/dual memory for demo (stdlib only)
# Layers:
#  - short_term: bounded ring buffer of recent states
#  - long_term: aggregated stats (mean, std) over history
#  - latent: counters about missing tests, rollbacks, alerts
# Persistence:
#  - memory/state.json (snapshot)
#  - memory/journal.ndjson (append-only log)

import json, os, time
from dataclasses import dataclass, asdict, field

@dataclass
class ZDMState:
    short_term: list = field(default_factory=list)
    long_term: dict = field(default_factory=lambda: {"n":0,"posterior_mean":0.0,"posterior_m2":0.0,"stability_mean":0.0,"stability_m2":0.0})
    latent: dict = field(default_factory=lambda: {"missing_tests":0,"rollbacks":0,"alerts":0})
    max_short: int = 64

    def to_json(self):
        return {"short_term": self.short_term, "long_term": self.long_term, "latent": self.latent, "max_short": self.max_short}

    @staticmethod
    def from_file(path: str):
        if not os.path.exists(path):
            return ZDMState()
        with open(path,"r",encoding="utf-8") as f:
            data = json.load(f)
        z = ZDMState()
        z.short_term = data.get("short_term", [])
        z.long_term = data.get("long_term", {"n":0,"posterior_mean":0.0,"posterior_m2":0.0,"stability_mean":0.0,"stability_m2":0.0})
        z.latent = data.get("latent", {"missing_tests":0,"rollbacks":0,"alerts":0})
        z.max_short = data.get("max_short", 64)
        return z

    def save(self, path: str):
        with open(path,"w",encoding="utf-8") as f:
            json.dump(self.to_json(), f, indent=2)

    def log(self, journal_path: str, entry: dict):
        entry = dict(entry)
        entry["t"] = time.time()
        with open(journal_path,"a",encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False)+"\n")

    def _update_welford(self, key_mean: str, key_m2: str, value: float):
        n = self.long_term["n"] + 1
        delta = value - self.long_term[key_mean]
        mean = self.long_term[key_mean] + delta/n
        m2 = self.long_term[key_m2] + delta*(value - mean)
        self.long_term[key_mean] = mean
        self.long_term[key_m2] = m2
        self.long_term["n"] = n

    def update(self, sample: dict):
        self.short_term.append(sample)
        if len(self.short_term) > self.max_short:
            self.short_term = self.short_term[-self.max_short:]

        if "posterior" in sample:
            self._update_welford("posterior_mean", "posterior_m2", float(sample["posterior"]))
        if "stability" in sample:
            self._update_welford("stability_mean", "stability_m2", float(sample["stability"]))

        if sample.get("test") is None:
            self.latent["missing_tests"] += 1
        if sample.get("rolled_back"):
            self.latent["rollbacks"] += 1

    def long_term_std(self, which: str) -> float:
        n = self.long_term["n"]
        if n < 2:
            return 0.0
        return (self.long_term[f"{which}_m2"]/(n-1))**0.5

    def dynamic_threshold(self) -> float:
        # ΔM11.3 adaptive threshold derived from long-term stability stats.
        mean = self.long_term.get("stability_mean", 0.0)
        std = self.long_term_std("stability")
        th = max(0.5, min(0.9, mean - 0.5*std))
        return th
