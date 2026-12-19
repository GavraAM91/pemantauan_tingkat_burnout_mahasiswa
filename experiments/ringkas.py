"""Ringkas hasil eksperimen menjadi tabel Markdown."""
import csv
import glob
import json
import os
import statistics


def mib(teks):
    v = teks.split("/")[0].strip()
    for suf, mul in (("GiB", 1024), ("MiB", 1), ("KiB", 1 / 1024), ("B", 1 / 1048576)):
        if v.endswith(suf):
            return float(v[: -len(suf)]) * mul
    return None


def baca_usage(label):
    cpu, mem = [], []
    path = f"experiments/results/usage-{label}.csv"
    if os.path.exists(path):
        for r in csv.DictReader(open(path)):
            cpu.append(float(r["cpu_persen"].rstrip("%")) / 100)  # docker: 100% = 1 core
            m = mib(r["mem_usage"])
            if m is not None:
                mem.append(m)
    return cpu, mem


def med(x): return f"{statistics.median(x):.2f}" if x else "-"
def mak(x): return f"{max(x):.2f}" if x else "-"
def ms(v): return f"{v:.0f}" if v is not None else "-"


print("| Skenario | Run | CPU median (core) | CPU puncak (core) | Mem median (MiB) | Mem puncak (MiB) | p95 (ms) | p99 (ms) | Gagal (%) |")
print("|---|---|---|---|---|---|---|---|---|")
for p in sorted(glob.glob("experiments/results/k6-*.json")):
    label = os.path.basename(p)[len("k6-"):-len(".json")]
    skenario, run = label.split("-run")
    m = json.load(open(p))["metrics"]
    d = m["http_req_duration"]
    gagal = m["http_req_failed"]["value"] * 100
    cpu, mem = baca_usage(label)
    print(f"| {skenario} | {run} | {med(cpu)} | {mak(cpu)} | {med(mem)} | {mak(mem)} | "
          f"{ms(d.get('p(95)'))} | {ms(d.get('p(99)'))} | {gagal:.2f} |")
