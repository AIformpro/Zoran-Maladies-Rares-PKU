
import json, os, subprocess, sys, pathlib

def run_env(env):
    cmd = [sys.executable, "main.py"]
    res = subprocess.run(cmd, cwd=str(pathlib.Path(__file__).resolve().parents[1]), env={**os.environ, **env}, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    return json.loads(res.stdout)

def test_positive_increases_posterior():
    data = run_env({"PKU_TEST":"pos"})
    assert data["posterior"] > 0.0

def test_negative_decreases_posterior():
    data = run_env({"PKU_TEST":"neg"})
    assert data["posterior"] < 0.01
