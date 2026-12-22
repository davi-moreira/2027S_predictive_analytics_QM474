#!/usr/bin/env python3
"""Score the LIVE round of Course Case Competition 3, S&P 500 Forecast (host-run, after the close of Fri Apr 23, 2027).

Kaggle freezes a community competition's answer key at launch, so the live month cannot be
scored on Kaggle. The host scores it with this script, which uses exactly the published metric
(`sp500_scoring.score`), and posts the standings on Brightspace.

Usage (from the repo root):
    python _course_case_competition/2027S/scripts/score_live_round.py --self-test
    python _course_case_competition/2027S/scripts/score_live_round.py \
        --submissions <folder with the Brightspace download> --groups 26 \
        [--late 05 11] [--not-reproduced 07] [--csv closes.csv] [--origin 2027-03-25] [--out <folder>]

The folder is searched with its subfolders (Brightspace makes one per team) for CSV files named
`NN_c3_live_forecast.csv` (NN = two-digit group number). Every file is validated with the same rules as Kaggle;
an invalid file is listed with the reason and is not ranked.

Rank points (the same formula in all three competitions; here R = 40):
    R x [0.5 + 0.5 x (N - rank) / (N - 1)],   N = teams with a valid, on-time file.
First place earns 40, last place 20, in equal steps. The rank uses the full-precision score; only an exact tie
shares the average rank. Invalid, late or missing: 0 and not counted in N. Not reproduced by the team's notebook:
0, and nobody else's rank changes.

Output (gitignored by default, `_adm/_competitions/2027S/c3_sp500/live_results/`): standings.csv (everything, for
grading), standings_to_post.csv (group, score, skill, rank: for Brightspace) and per_row_losses.csv.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import sp500_scoring as sc  # noqa: E402
from build_competition_files import LIVE_ORIGIN, PRIVATE, drop_unfinished_day, load_close  # noqa: E402

RANK_POINTS = 40.0       # R: the rank part of Competition 3 (points out of the competition's 100)
NAME_PENALTY = -10       # wrong file name
FILE_NAME = re.compile(r"^(\d{2})_c3_live_forecast\.csv$")


def rank_points(ranks: pd.Series, n: int, r: float = RANK_POINTS) -> pd.Series:
    """Shared formula: R x [0.5 + 0.5 x (N - rank)/(N - 1)]; a single ranked team earns R."""
    if n == 1:
        return pd.Series(float(r), index=ranks.index)
    return r * (0.5 + 0.5 * (n - ranks) / (n - 1))


def standings(folder, close: pd.Series, origin, late=(), not_reproduced=(), groups: int | None = None):
    """Validate, score and rank every CSV under `folder`. Returns (standings, per-row losses, truth, benchmark score)."""
    sol = sc.truth_rows(close, [origin])
    bench_score = sc.score(sol, sc.benchmark_rows(sol), "id")
    rows, per_row = [], []
    for f in sorted(Path(folder).rglob("*.csv")):
        m = FILE_NAME.match(f.name)
        nn = m.group(1) if m else None
        row = {"group": f"Group {nn}" if m else f"(misnamed) {f.name}", "file": str(f.relative_to(folder)),
               "valid": False, "score": np.nan, "skill_vs_random_walk": np.nan,
               "name_penalty": 0 if m else NAME_PENALTY, "problem": ""}
        if nn in late:
            row["problem"] = "late: not ranked"
        else:
            try:
                sub = pd.read_csv(f)
                s = sc.score(sol, sub, "id")
                row.update(valid=True, score=s, skill_vs_random_walk=sc.skill_vs_benchmark(s, bench_score))
                q = sub.set_index("id").loc[sol["id"], sc.QCOLS].to_numpy(float)
                u = sol["y"].to_numpy()[:, None] - q
                loss = np.maximum(sc.TAUS * u, (sc.TAUS - 1) * u).mean(axis=1) / (
                    sol["scale"].to_numpy() * np.sqrt(sol["h"].to_numpy()))
                per_row += [{"group": row["group"], "h": h, "loss": x} for h, x in zip(sol["h"], loss)]
            except Exception as e:  # invalid file: keep it in the table with its reason, unranked
                row["problem"] = str(e)
        rows.append(row)
    if not rows:
        raise SystemExit(f"No CSV files under {folder}")
    st = pd.DataFrame(rows)
    dup = st.loc[st["group"].duplicated(keep=False), ["group", "file"]]
    if len(dup):
        raise SystemExit("Two files for the same group; keep only the final submission and run again:\n"
                         + dup.to_string(index=False))
    if groups:
        have = set(st["group"])
        missing = [f"Group {g:02d}" for g in range(1, groups + 1) if f"Group {g:02d}" not in have]
        st = pd.concat([st, pd.DataFrame([{"group": g, "file": "", "valid": False, "name_penalty": 0,
                                           "problem": "no file with this group number"} for g in missing])],
                       ignore_index=True) if missing else st
    n = int(st["valid"].sum())
    st["rank"] = st["score"].rank(method="average")                 # full precision; exact ties share the average
    st["rank_points"] = rank_points(st["rank"], n).fillna(0.0) if n else 0.0
    failed = st["group"].isin([f"Group {x}" for x in not_reproduced])
    st.loc[failed, "rank_points"] = 0.0
    st.loc[failed, "problem"] = "notebook does not reproduce the file: rank points 0"
    st = st.sort_values(["valid", "score", "group"], ascending=[False, True, True]).reset_index(drop=True)
    return st, pd.DataFrame(per_row), sol, bench_score


def _self_test() -> None:
    # 1. the formula, against hand values: 26 teams, R = 40 -> 40, 39.2, ..., 20 (step 0.8)
    p = rank_points(pd.Series(np.arange(1, 27, dtype=float)), 26)
    assert np.isclose(p.iloc[0], 40) and np.isclose(p.iloc[1], 39.2) and np.isclose(p.iloc[-1], 20)
    assert np.allclose(np.diff(p), -0.8)
    assert np.isclose(rank_points(pd.Series([1.0]), 1).iloc[0], 40)
    assert np.allclose(rank_points(pd.Series([1.0, 26.0]), 26, r=70), [70, 35])       # Competitions 1 and 2
    # 2. an exact tie shares the average rank; a difference in the last digits does not
    r = pd.Series([0.2, 0.1, 0.2, 0.2 + 1e-15]).rank(method="average")
    assert r.tolist() == [2.5, 1.0, 2.5, 4.0]
    assert np.allclose(rank_points(r, 4), [30, 40, 30, 20])
    # 3. end to end on simulated prices
    rng = np.random.default_rng(474)
    days = pd.bdate_range("2025-01-01", periods=400)
    close = pd.Series(5000 * np.exp(np.cumsum(rng.normal(0, 0.01, len(days)))), index=days)
    origin = days[350]
    bench = sc.benchmark_rows(sc.truth_rows(close, [origin]))
    with tempfile.TemporaryDirectory() as td:
        def put(name, k, sub=""):
            d = Path(td) / sub
            d.mkdir(exist_ok=True)
            t = bench.copy()
            t[sc.QCOLS] *= k
            t.to_csv(d / name, index=False)
        put("01_c3_live_forecast.csv", 1.0, "team one")             # a subfolder, as Brightspace writes them
        put("02_c3_live_forecast.csv", 1.0)                         # exact tie with 01
        put("03_c3_live_forecast.csv", 4.0)
        put("04_c3_live_forecast.csv", -1.0)                        # crossing quantiles: invalid
        put("05_c3_live_forecast.csv", 0.9)                         # late
        put("06_c3_live_forecast.csv", 6.0)                         # not reproduced
        put("live_forecast.csv", 8.0)                               # wrong name: ranked, -10
        st, _, _, b = standings(td, close, origin, late=["05"], not_reproduced=["06"], groups=7)
        st = st.set_index("group")
        assert st["valid"].sum() == 5 and st.loc["Group 01", "score"] == b
        assert st.loc["Group 01", "rank"] == st.loc["Group 02", "rank"] == 1.5
        assert np.isclose(st.loc["Group 01", "rank_points"], 40 * (0.5 + 0.5 * 3.5 / 4))
        assert st.loc["Group 03", "rank"] == 3 and np.isclose(st.loc["Group 03", "rank_points"], 30)
        assert "non-decreasing" in st.loc["Group 04", "problem"] and st.loc["Group 04", "rank_points"] == 0
        assert np.isnan(st.loc["Group 05", "rank"]) and st.loc["Group 05", "rank_points"] == 0
        assert st.loc["Group 06", "rank"] == 4 and st.loc["Group 06", "rank_points"] == 0
        mis = st.loc["(misnamed) live_forecast.csv"]
        assert mis["rank"] == 5 and np.isclose(mis["rank_points"], 20) and mis["name_penalty"] == -10
        assert st.loc["Group 07", "problem"].startswith("no file")
        put("03_c3_live_forecast.csv", 1.0, "second upload")
        try:
            standings(td, close, origin)
        except SystemExit as e:
            assert "Group 03" in str(e)
        else:
            raise AssertionError("two files for one group must stop the run")
    # 4. a price in progress is never used as a close
    noon, evening = (pd.Timestamp(f"{days[-1]:%Y-%m-%d} {h}:00", tz="America/New_York") for h in (12, 18))
    assert len(drop_unfinished_day(close, noon)) == len(close) - 1 and len(drop_unfinished_day(close, evening)) == len(close)
    print("score_live_round self-test: all checks passed")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--submissions", help="folder with the files downloaded from Brightspace")
    ap.add_argument("--groups", type=int, help="number of groups; lists the ones with no file")
    ap.add_argument("--late", nargs="*", default=[], metavar="NN", help="groups that submitted late (not ranked)")
    ap.add_argument("--not-reproduced", nargs="*", default=[], metavar="NN",
                    help="groups whose notebook does not regenerate the file (rank points 0)")
    ap.add_argument("--csv", help="CSV of daily closes (Date, Close); default: Yahoo Finance via yfinance")
    ap.add_argument("--origin", default=str(LIVE_ORIGIN.date()), help="live origin (default 2027-03-25)")
    ap.add_argument("--out", default=str(PRIVATE / "live_results"))
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return _self_test()
    if not a.submissions:
        ap.error("--submissions is required")

    st, per_row, sol, bench_score = standings(a.submissions, load_close(a.csv), a.origin, a.late, a.not_reproduced,
                                              a.groups)
    print("Live truth (percent log return from the origin close):")
    print(sol[["id", "target_date", "y", "scale"]].round(4).to_string(index=False))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    st.to_csv(out / "standings.csv", index=False)
    valid = st[st["valid"]]
    valid[["rank", "group", "score", "skill_vs_random_walk"]].round({"score": 6, "skill_vs_random_walk": 4}).to_csv(
        out / "standings_to_post.csv", index=False)
    if len(per_row):
        per_row.pivot(index="group", columns="h", values="loss").to_csv(out / "per_row_losses.csv")
    print(f"\nRandom-walk benchmark score: {bench_score:.4f}")
    print(st[["group", "valid", "score", "skill_vs_random_walk", "rank", "rank_points", "name_penalty", "problem"]]
          .round(4).to_string(index=False))
    print(f"\n{int((valid['score'] < bench_score).sum())} of {len(valid)} ranked teams beat the random-walk benchmark this month.")
    print(f"Results written to {out}")


if __name__ == "__main__":
    main()
