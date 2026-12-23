# Audit O2 - Stoppregel des Wolff-Sweeps

> **Status:** Befund mit Gate-Log, 2026-12-23. Coworker Research / Coworkerz.
> Code: `src/261223 PHY055 wolff stopping-rule audit v01.py`.
> Evidenz: `results/261223 PHY055 wolff stopping-rule audit report.{json,txt}`.

## Befund
Der Wolff-Sweep des Repos (PHY026, PHY045 und alle Module, die ihn benutzen:
exakte Liste: `LEGACY_TARGET_RULE` in `tests/test_phy058_posthoc_and_o2_guard.py`) baut
Cluster, bis die Zahl geflippter Spins den Zielwert erreicht, und misst dann.
Der Messzeitpunkt haengt damit von der Clustergroesse ab: gemessen wird
bevorzugt nach grossen Clustern. Die Einzelzuege erfuellen detaillierte
Balance, die gemessene Teilfolge ist trotzdem verzerrt.

- Exakt loesbarer XY-Ring (N = 16, beta = 2): alte Regel weit ausserhalb,
  feste Clusterzahl und lokales Metropolis innerhalb der Fehler.
- 2D, L = 16: Upsilon/T um rund +0.3 bis +0.5 % zu gross.

## Folge
1. Upsilon-Ergebnisse: Verzerrung klein und mit L fallend.
2. Korrelationsverhaeltnis R = G(L/2)/G(L/4): R haengt nur schwach von K ab
   (dR/dlnK = 0.078); schon 0.1 % Verzerrung in R verschiebt K_eff um gut 1 %.
   Bei L = 16 ist R unauffaellig. Bei grossen L zeigten Pilotlaeufe (T = 0.56,
   ohne Gate-Log) R = 0.92811(36) statt 0.92680(28) bei L = 96.
   **PHY049 (W4 v03) misst genau R.** NR-PHY049-01 bleibt
   als Lauf-Ergebnis stehen (INCONCLUSIVE), seine Rohdaten sind aber fuer eine
   T_BKT-Lage nicht verwendbar, auch nicht das nachtraegliche Minimum 0.5753.
3. Mixing-Gates (PHY052) und Kalt/heiss-Vergleiche koennen den Fehler nicht
   sehen: er betrifft alle Ketten gleich.

## Regel ab jetzt
Zwischen zwei Messungen liegt eine vorab FESTE Zahl von Cluster-Zuegen. Neue
Wolff-Kernel brauchen ein exaktes Orakel (Ring), nicht nur VAL-BIT und Mixing.
Alte Module werden nicht still geaendert (Lineage, Fingerprint W4 v03).

## Nachtrag 2026-12-23 (nach der W4-v04-Produktion): grosse L mit Gate-Log
`results/261223 PHY058 post-hoc O2 impact report.{json,txt}`, Teil (a), Abstand
X_R - X_Fluss je L (nachtraeglich):
- alte Regel (PHY049): +0.003 (L=48), +0.014 (96), +0.028 (144), +0.038 (192)
- feste Clusterzahl (PHY056): -0.007 (48), -0.006 (108), -0.007 (160), -0.002 (240)

Die Pilot-Aussage zu R ist damit belegt: der Fehler im Verhaeltnis waechst mit L.
Vorbehalt: der Vergleich nutzt den v04-Fluss als Bezug.
