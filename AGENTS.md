---
format: agents.md
version: "1.0"
project: Phi-Hex
---

# AGENTS.md — Phi-Hex

KI-Coding-Agent-Anweisungen. Reihenfolge: §1 Working agreements > §2 Conventions > §3 Don't > §4 When stuck.

## Project
- **Was:** XY-Modell / BKT-Physik auf Dreiecks- und Honeycomb-Gittern: Helicity-Modulus, Nelson-Kosterlitz-Sprung, Wolff-Cluster, Finite-Size-Scaling.
- **Stack:** Python >= 3.12 (numpy/scipy fuer volle Laeufe; CI = Syntax + Lint). py3.10/3.11
  fleet-weit gedroppt (Marco-Entscheid 2026-07-14) -> numpy >= 2.5.1 (Requires-Python >=3.12).
  numba optional (seit 2026-09-26, PHY044-WL; auf main seit der Supersession #50/#52/#54):
  Kernel-Zwillinge nur mit Bit-Identitaets-Gate gegen den Python-Kernel einsetzen; fuer
  reproduzierbare Laeufe BLAS auf 1 Thread pinnen (`OPENBLAS_NUM_THREADS=1`; Befund #50
  21b51d1, OpenBLAS 0.3.34: np.dot haengt ab n=12288 (honeycomb L=64) bitweise von der
  Thread-Zahl ab, bis n=6912 (L=48) nicht). Alle Numba-Module ERZWINGEN den Pin
  (`os.environ[...] = "1"` vor dem numpy-Import), kein `setdefault` (seit Codex-Review
  #75 auch PHY044-WL/045/046/048; Test `test_codex75_review_findings.py`). Den
  PHY045-Mess-Kernel nur ueber `production_run_backend()` beziehen (VAL-BIT je Prozess).
  Prozess-Pools nur ueber `PHY045.job_pool` / `map_jobs` bauen, nie `ProcessPoolExecutor()`
  mit geerbtem Standard-Kontext (Python 3.14: forkserver, Kinder koennen die per Kunstnamen
  geladenen Module nicht importieren).
- **Wolff-Messungen (Audit O2, 2026-12-23):** Zwischen zwei Messungen liegt eine vorab FESTE Zahl
  von Cluster-Zuegen (`PHY055.MODE_FIXED`). Die alte Regel "Cluster, bis N Spins geflippt sind"
  verzerrt; sie bleibt nur in den Alt-Modulen (Lineage), Allowlist und Waechter:
  `tests/test_phy058_posthoc_and_o2_guard.py`. Neue Messkernel brauchen ein exaktes Orakel
  (Ring, `PHY055.ring_exact`), nicht nur VAL-BIT und Mixing. Laufende Produktionen: Dateien im
  `FINGERPRINT` bis zur Adjudikation nicht anfassen.
- **Provenance:** `SOURCES.md` ist die Integritaets-Wahrheit (SHA-256 je Quelldatei). Quelle ist
  Drive `0Phi Hex` + `Universe 2.0\Hqstphi Hex` (KEINE dde-Doppelhaltung - anders als hex-hqst/u2/u6/hexa-ntk).

## Working agreements
1. **Reality-Anchor.** "Tests N/N PASS (verified <date>)" statt "sollte gehen". Gate-Logs in `results/` sind die Evidenz.
2. **Lineage ehrlich.** Vorgaenger nach `archive/`, RETRACTED-Material klar markieren, nie still ersetzen.
3. **SHA-First.** Neue Quelldateien nur mit SOURCES.md-Eintrag (Quelle + SHA-256 + mtime).

## Conventions
- Specs in `spec/` sind Vertrags-Quelle; Code folgt der Spec.
- Negativ-Results (NEG*/NR*) sind Buerger erster Klasse — nie loeschen.

## Branch & PR conventions (agents)
- **One agent = one branch prefix:** `claude/<task>` (Claude Code), `codex/<task>` (OpenAI Codex), `bot/<task>` (CI/automation). Human-led: `feat|fix|docs/<task>`.
- **Agent output opens as a Draft PR**; ready erst nach verifizierter Definition-of-Done.
- **Label agent PRs:** `agent:claude` / `agent:codex` / `agent:bot`.
- **Auto-merge over manual merge** (`gh pr merge --auto --squash`); zweiter paralleler PR rebased.
- **No concurrent agent pushes** auf dieses Repo — sequenziell ordnen.

## Don't
- Don't merge mit rotem `compile`-Gate.
- Don't commit or leak secrets, tokens, `.env` files or credentials — auch nicht in Logs, Commit-Messages oder Test-Fixtures.
- Don't claim physics results without a gate-log in `results/`.
- Don't delete or rewrite `SOURCES.md`-Eintraege (append-only Lineage).

## When stuck
- `README.md` (Struktur/Status) -> `SOURCES.md` (Herkunft) -> Engine-Header (Selftest-Anleitung).
- Eskalation nach 3 Fehlversuchen am selben Schritt: Draft-PR/Issue statt Loop.

