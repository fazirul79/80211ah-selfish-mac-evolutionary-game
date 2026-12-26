#!/usr/bin/env python3
"""
Model C-compliant Monte Carlo simulator v2.

Purpose
-------
A stochastic implementation of the *frozen Model C probability model*.
It is intentionally NOT the previous explicit per-station countdown simulator.
Each generic virtual contention slot samples independent class-specific
attempt indicators using the converged Model C tau_h and tau_s. Conditional
collision probabilities therefore follow Model C's finite-population closure.

This is a model-compliance sampler, not a full IEEE 802.11ah MAC simulator.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
import numpy as np
import pandas as pd

N_TOTAL = 40
CW_H = 15
CW_S = 2
CW_MAX = 1023
M = 6
R = 7
SLOT_US = 52.0
DIFS_US = 264.0
SIFS_US = 160.0
PAYLOAD_BITS = 512
SEED_BASE = 920_000_000

def cw(cwmin: int, stage: int) -> int:
    return min((2 ** min(stage, M)) * (cwmin + 1), CW_MAX + 1)

def renewal_tau(p: float, cwmin: int) -> float:
    weights = np.array([p ** q for q in range(R + 1)], dtype=float)
    windows = np.array([cw(cwmin, q) for q in range(R + 1)], dtype=float)
    denom = np.sum(weights * ((windows - 1.0) / 2.0 + 1.0))
    return float(np.sum(weights) / denom)

def solve_model_c(K: int, eps: float, lam: float = 0.5,
                  tol: float = 1e-12, max_iter: int = 200_000) -> dict:
    n = N_TOTAL // K
    ns = int(round(n * eps))
    nh = n - ns
    if nh < 1 or ns < 1:
        raise ValueError("Mixed-population Model C requires nh, ns >= 1")
    th, ts = 0.01, 0.05
    for it in range(1, max_iter + 1):
        ph = 1.0 - (1.0 - th) ** (nh - 1) * (1.0 - ts) ** ns
        ps = 1.0 - (1.0 - th) ** nh * (1.0 - ts) ** (ns - 1)
        nth = renewal_tau(ph, CW_H)
        nts = renewal_tau(ps, CW_S)
        err = max(abs(nth - th), abs(nts - ts))
        th = (1.0 - lam) * th + lam * nth
        ts = (1.0 - lam) * ts + lam * nts
        if err < tol:
            break
    else:
        raise RuntimeError(f"Model C fixed point did not converge for K={K}, eps={eps}")
    # Recompute at converged values.
    ph = 1.0 - (1.0 - th) ** (nh - 1) * (1.0 - ts) ** ns
    ps = 1.0 - (1.0 - th) ** nh * (1.0 - ts) ** (ns - 1)
    pidle = (1.0 - th) ** nh * (1.0 - ts) ** ns
    psh = th * (1.0 - th) ** (nh - 1) * (1.0 - ts) ** ns
    pss = ts * (1.0 - ts) ** (ns - 1) * (1.0 - th) ** nh
    psucc = nh * psh + ns * pss
    ptr = 1.0 - pidle
    pcoll = ptr - psucc

    # Use the event durations embedded in the frozen Model C analytical
    # baseline (also recorded in the Experiment-17 analytical source).
    # These are the exact durations that reproduce Table 7 goodput values.
    # Do not silently substitute the later Exp73 ACK-timeout experiment here.
    t_success = 2424.0
    t_collision = 2276.0
    t_data = float("nan")  # decomposition is not used by this frozen baseline
    mean_slot = pidle * SLOT_US + psucc * t_success + pcoll * t_collision
    goodput_bps = (psucc * PAYLOAD_BITS) / (mean_slot / 1e6)

    return dict(K=K, epsilon=eps, n=n, nh=nh, ns=ns,
                tau_h=th, tau_s=ts, p_h=ph, p_s=ps,
                P_idle=pidle, P_success=psucc, P_collision=pcoll,
                T_data_us=t_data, T_success_us=t_success,
                T_collision_us=t_collision, mean_virtual_slot_us=mean_slot,
                aggregate_goodput_bps=goodput_bps,
                fixed_point_iterations=it, fixed_point_residual=err)

def simulate_slots(mc: dict, seed: int, n_events: int) -> dict:
    """Independent generic-slot Bernoulli sampler, exactly following Model C."""
    rng = np.random.default_rng(seed)
    nh, ns = mc["nh"], mc["ns"]
    th, ts = mc["tau_h"], mc["tau_s"]
    # Vectorized in manageable batches.
    batch = 200_000
    counts = dict(idle=0, success=0, collision=0,
                  attempts_h=0, attempts_s=0, failed_h=0, failed_s=0,
                  payload_bits=0)
    elapsed_us = 0.0
    left = n_events
    while left:
        m = min(batch, left)
        ah = rng.random((m, nh)) < th
        ass = rng.random((m, ns)) < ts
        ch = ah.sum(axis=1)
        cs = ass.sum(axis=1)
        total = ch + cs
        idle = total == 0
        success = total == 1
        collision = total >= 2
        counts["idle"] += int(idle.sum())
        counts["success"] += int(success.sum())
        counts["collision"] += int(collision.sum())
        counts["attempts_h"] += int(ch.sum())
        counts["attempts_s"] += int(cs.sum())
        # Every transmitting station fails if two or more stations transmit.
        counts["failed_h"] += int(ch[collision].sum())
        counts["failed_s"] += int(cs[collision].sum())
        counts["payload_bits"] += int(success.sum()) * PAYLOAD_BITS
        elapsed_us += (int(idle.sum()) * SLOT_US +
                       int(success.sum()) * mc["T_success_us"] +
                       int(collision.sum()) * mc["T_collision_us"])
        left -= m
    return dict(seed=seed, n_events=n_events,
        access_h=counts["attempts_h"]/(nh*n_events),
        access_s=counts["attempts_s"]/(ns*n_events),
        collision_h=counts["failed_h"]/counts["attempts_h"],
        collision_s=counts["failed_s"]/counts["attempts_s"],
        throughput_bps=counts["payload_bits"]/(elapsed_us/1e6),
        P_idle=counts["idle"]/n_events,
        P_success=counts["success"]/n_events,
        P_collision=counts["collision"]/n_events,
        elapsed_us=elapsed_us)

def simulate_successful_delay(mc: dict, seed: int, n_packets: int) -> dict:
    """Vectorized tagged renewal-cycle sampler under Model C stage reachability."""
    rng = np.random.default_rng(seed)
    out = {}
    for cls, cwmin, p in (("h", CW_H, mc["p_h"]), ("s", CW_S, mc["p_s"])):
        delay = np.zeros(n_packets, dtype=float)
        active = np.ones(n_packets, dtype=bool)
        success_delays = []
        n_drop = 0
        for q in range(R + 1):
            idx = np.flatnonzero(active)
            if idx.size == 0:
                break
            W = cw(cwmin, q)
            b = rng.integers(0, W, size=idx.size)
            delay[idx] += b * mc["mean_virtual_slot_us"]
            collided = rng.random(idx.size) < p
            delay[idx[collided]] += mc["T_collision_us"]
            succeeded = ~collided
            if np.any(succeeded):
                good_idx = idx[succeeded]
                delay[good_idx] += mc["T_success_us"]
                success_delays.append(delay[good_idx].copy())
                active[good_idx] = False
            if q == R:
                n_drop = int(collided.sum())
                active[idx[collided]] = False
        vals = np.concatenate(success_delays) if success_delays else np.array([np.nan])
        out[f"delay_{cls}_us"] = float(vals.mean())
        out[f"success_fraction_{cls}"] = float(vals.size/n_packets)
        out[f"drop_fraction_{cls}"] = float(n_drop/n_packets)
    return out

def run_campaign(outdir: Path, runs: int, n_events: int, n_packets: int):
    outdir.mkdir(parents=True, exist_ok=True)
    analytical, raw = [], []
    for K in (1,2,4):
        for eps in (0.1,0.2,0.3):
            mc = solve_model_c(K, eps)
            analytical.append(mc)
            for r in range(runs):
                seed = SEED_BASE + (K*1000) + int(eps*100)*10 + r
                slot = simulate_slots(mc, seed, n_events)
                delay = simulate_successful_delay(mc, seed+50_000_000, n_packets)
                raw.append(dict(**{k:mc[k] for k in ("K","epsilon","n","nh","ns")},
                    run=r+1, **slot, **delay))
            print(f"completed K={K}, eps={eps:.1f}", flush=True)
    a = pd.DataFrame(analytical)
    d = pd.DataFrame(raw)
    a.to_csv(outdir/"modelc_v2_analytical_reference.csv", index=False)
    d.to_csv(outdir/"modelc_v2_raw_runs.csv", index=False)
    metrics = [
        ("access_h","tau_h","Access_H"),("access_s","tau_s","Access_S"),
        ("collision_h","p_h","Collision_H"),("collision_s","p_s","Collision_S"),
        ("throughput_bps","aggregate_goodput_bps","Throughput"),
        
    ]
    summary=[]
    for (K,eps),g in d.groupby(["K","epsilon"]):
        row={"K":K,"epsilon":eps,"runs":len(g)}
        for col in d.columns:
            if col in ("access_h","access_s","collision_h","collision_s","throughput_bps",
                       "P_idle","P_success","P_collision","delay_h_us","delay_s_us"):
                row[col+"_mean"]=g[col].mean()
                row[col+"_sd"]=g[col].std(ddof=1)
                row[col+"_cv_pct"]=100*g[col].std(ddof=1)/abs(g[col].mean()) if g[col].mean()!=0 else np.nan
        summary.append(row)
    pd.DataFrame(summary).to_csv(outdir/"modelc_v2_summary_by_config.csv", index=False)
    # Per metric/config MAPE relative to Model C reference.
    merged=d.groupby(["K","epsilon"]).mean(numeric_only=True).reset_index().merge(a,on=["K","epsilon"])
    errors=[]
    for sim, ana, label in metrics:
        merged[label+"_APE_pct"]=100*np.abs(merged[sim]-merged[ana])/np.abs(merged[ana])
        errors.append({"metric":label,"MAPE_pct":merged[label+"_APE_pct"].mean()})
    merged.to_csv(outdir/"modelc_v2_config_comparison.csv",index=False)
    pd.DataFrame(errors).to_csv(outdir/"modelc_v2_mape.csv",index=False)
    report = f"""# Model C-compliant Simulator v2 — Initial Validation

## Scope
This implementation samples generic contention events directly from the frozen Model C class-specific attempt probabilities. It does not use individual MAC backoff counters and must not be described as a full independent IEEE 802.11ah MAC simulator.

## Protocol
- Configurations: K = 1, 2, 4; epsilon = 0.1, 0.2, 0.3.
- Independent runs/configuration: {runs}.
- Generic virtual contention events/run: {n_events:,}.
- Tagged service cycles/class/run: {n_packets:,}.
- Frozen Model C event durations: T_success=2424 us; T_collision=2276 us. (Exp73 ACK=720 us is a separate historical timing campaign.)
- Seed namespace: {SEED_BASE}.
- Model C fixed point solved with lambda=0.5 and tolerance 1e-12.

## Implementation boundary
- Attempts are generated as independent Bernoulli variables with class-specific probabilities tau_h and tau_s.
- Tagged collision probabilities follow the Model C finite-population equations.
- Idle, success, and collision event probabilities follow the Model C slot-event equations.
- Throughput uses the Model C event durations and aggregate success probability.
- Delay is a separate tagged renewal Monte Carlo: each retry stage is reached with probability p_i^q, uses a uniform backoff counter, and successful service cycles alone contribute to the mean.

## Interpretation
The slot-level sampler is expected to reproduce Model C access, collision, event probabilities, and goodput within Monte Carlo uncertainty. Such agreement is a compliance check by construction, not independent validation of Model C. Delay is a separate stochastic realization of the stated renewal assumptions and must be checked against a fully specified analytical delay equation before use in the manuscript.
"""
    (outdir/"MODEL_C_SIMULATOR_V2_REPORT.md").write_text(report)
    return a,d,pd.DataFrame(summary),merged,pd.DataFrame(errors)

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--outdir",default="/mnt/data/modelc_simulator_v2")
    ap.add_argument("--runs",type=int,default=15)
    ap.add_argument("--events",type=int,default=1_000_000)
    ap.add_argument("--packets",type=int,default=100_000)
    args=ap.parse_args()
    run_campaign(Path(args.outdir),args.runs,args.events,args.packets)
