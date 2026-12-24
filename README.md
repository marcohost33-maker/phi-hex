# Phi-Hex

[![ci](https://github.com/marcohost33-maker/phi-hex/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/marcohost33-maker/phi-hex/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)
[![Python >= 3.12](https://img.shields.io/badge/python-%E2%89%A5%203.12-blue.svg)](requirements-dev.txt)

**English summary:** Phi-Hex studies the 2D XY model and the
Berezinskii-Kosterlitz-Thouless (BKT) transition on triangular, honeycomb and
kagome lattices, with the square lattice as a validation case. It uses the
helicity modulus, Wolff cluster updates, Wang-Landau densities of states and
finite-size scaling. It is a research pipeline with integrity gates, not a
library; the numbers below are internal results, not published reference
values. The documentation is in German.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/figures/phy042_helicity_honeycomb_dark.png">
  <img src="docs/figures/phy042_helicity_honeycomb_light.png" width="720"
       alt="Helicity modulus versus temperature on the honeycomb lattice for L = 24, 32 and 48, with the BKT criterion line 2T/pi and the reference temperature 0.573">
</picture>

*Helicity modulus Υ(T) on the honeycomb lattice, L = 24/32/48 (Wang–Landau, PHY042), next to the
BKT criterion Υ = 2T/π. Every point is read from the committed gate report
`results/260707 PHY042 honeycomb wl-fss L24-32-48 gate report.json`. Faded segments lie outside
the quotable domain; L = 24 ran with a single walker, so its spread is unmeasured and the whole
curve stays faded (W4 erratum, Issue #45). This is a pipeline result, **not** a new T_BKT best value (see *Mess-Stand*).
Regenerate with `python docs/figures/make_readme_figure.py`.*

**Was:** Phi-Hex misst die BKT-Uebergangstemperatur des 2D-XY-Modells auf
Dreiecks-, Honeycomb- und Kagome-Gittern (Wolff, Wang-Landau, Finite-Size-Scaling).
**Stand:** Forschungs-Pipeline mit Integritaets-Gates, keine publizierten Bestwerte.
Die CI-Gates (ruff, compileall, `pytest -m "not slow"`) laufen gruen; nicht alle
Mess-Gates: die Neu-Rechnungen PHY028/PHY039/PHY040 vom 2026-07-10 melden
`OVERALL: FAIL` (1%-Validierungsanker, Dip ausserhalb des T-Fensters bzw.
Finite-Size-Befund; siehe Audit-Hinweis unter *Mess-Stand*).
Letztes Release: `v0.2.1` (2026-06-19); dieses README beschreibt den
neueren Stand bis PHY060 (2026-12-24), der noch nicht als Release markiert ist.
Zitieren: siehe [Zitieren](#zitieren).

> **Status:** Forschungs-Repo (oeffentlich seit 2026-08-17) | XY/BKT-Physik auf Dreiecks-, Honeycomb- und Kagome-Gittern.  
> **Lizenz:** Apache-2.0 | **Lineage/Provenance:** siehe `SOURCES.md`.  
> **Aktueller Mess-Stand (2026-12-24):** T_BKT honeycomb 0.5661 +/- 0.0007 (W4 v04), triangular 1.4646 +/- 0.0016, kagome 0.8151 +/- 0.0009 (W5); alle vorregistriert, alle Gates PASS, **FINDINGS, keine Bestwerte**, Cross-Family-Review offen. Triangular trifft die Hochtemperaturreihe (z = -0.33). Siehe *W5* und *W4 v04*. Audit O2: die alte Wolff-Stoppregel verzerrt.  
> **Frueherer Review-Stand:** Review-Nachtrag 2026-08-08 (`spec/260710 ... v01.md` §4): Messpipeline erneut gegen unabhaengige Orakel defektfrei; PHY040-M3-Guard, Lint-Baseline-Pin, O8/O9 inventarisiert. PHY043 (Audit O1): konventionsfreier Quercheck triangular — qualitativ konsistent mit der Referenz-Lage, 1%-Diskriminierung unbewertet (siehe unten). Davor: Code-Audit 2026-07-10: P0-Geometrie-Fix im Quadratgitter (PHY028/039/040 neu gerechnet, V&V-Anker ehrlich auf ~1% herabgestuft), Pol-Guards in allen Paar-Schaetzern; PHY042/PR #20 als Pipeline-Finding, **kein neuer T_BKT-Bestwert** (Grenzen NR-PHY042-02/03).

Phi-Hex untersucht das 2D-XY-Modell und BKT-Physik auf periodischen Gittern: Helicity-Modulus, Nelson-Kosterlitz-Sprung, Wolff-Cluster, Wang-Landau-DOS und Finite-Size-Scaling.

## Was Phi-Hex ausdruecklich NICHT ist

- **Keine publizierte Arbeit und kein Referenzwert.** Die Tabelle unter *Mess-Stand*
  zeigt **interne** Staende, eingeordnet relativ zu Literaturankern — kein neuer
  T_BKT-Bestwert. Ein Bestwert-Claim braucht Cross-Family-Review (siehe letzter Abschnitt).
- **Keine Bibliothek.** Kein PyPI-Paket, keine stabile API, keine SemVer-Zusage; die
  Module sind Experiment-Skripte mit Datums-Praefix im Dateinamen.
- **Kein allgemeiner MC-Baukasten.** Der Code ist auf XY/BKT auf den hier genannten
  Gittern zugeschnitten.
- **Gruene Gates sind kein Physik-Beweis.** Die Pipeline-Gates pruefen Integritaet
  (Determinismus, Orakel, Rand-Leak, Domaenen-Guards), nicht die Richtigkeit einer
  physikalischen Aussage. Wo ein Gate ehrlich FAIL meldet, steht das so im README.
- **Kein Ersatz fuer die Specs.** Jede Zahl hier hat ihren Vertrag in `spec/` und ihren
  Lauf in `results/`; ohne diese beiden ist eine Zahl aus diesem README nicht zitierfaehig.

## Konvention: Helicity-Modulus per Site (historisch; Vergleich mit 2T/pi nur je Flaeche)

> **Hinweis 2026-12-23:** Die Aussage im naechsten Absatz ist ueberholt. Das
> Nelson-Kosterlitz-Kriterium 2T/pi gilt fuer Upsilon je **Flaeche**. W4 v04 prueft
> das normierungsfrei auf honeycomb: der Kopplungswert aus G(L/2)/G(L/4) stimmt mit
> Upsilon je Flaeche bis auf -0.007 ueberein (Quadratgitter: -0.010), je Site liegt er
> um 0.33 daneben (`results/261223 PHY057 ...`). PHY043/PHY045 zeigten das schon fuer
> triangular bzw. mehrere Gitter. Die per-Site-Orakel unten bleiben als Orakel der
> alten Kernel richtig; per-Site-T_BKT-Werte der Tabelle *Mess-Stand* sind Lineage.

Seit dem Audit vom 2026-06-04 wird der Helicity-Modulus per Site normiert. Das ersetzt die fruehere Flaechen-Normierung, die T_BKT um etwa 15 % ueberschaetzt hatte.

Wichtige Orakel:

- Triangular: `Upsilon(0) = 1.5 J` per Site.
- Honeycomb: `Upsilon_2(0) = 3/4 J` per Site.
- Honeycomb ground state: `E0/N = -3J/2`.

## Honeycomb-Referenzen: Referenzband, kein Einzelanker

Ab PR #18/PHY041 gilt `spec/260703 PHI HEX honeycomb reference conventions audit v01.md` als Vertragsquelle. Honeycomb-Werte werden nicht mehr als ein einzelner harter Referenzwert gefuehrt, sondern als Band mit Quelle, Observable und beta/T-Konvention.

| Quelle / Stand | Kanal | T-Form fuer Vergleich | Rolle |
|---|---|---:|---|
| arXiv:2501.07388v1 / J. Phys. A 2025 | Multi-Lattice-FSS | 0.573 (rough estimate) | Zusatzanker ohne zitierte Fehlerbar |
| Jiang, PTEP 2024 103A02 (publiziert) | NN | 0.572 +/- 0.003 | aktueller Honeycomb-Anker |
| Jiang, PTEP 2024 103A02 (publiziert) | Helicity | 0.576 +/- 0.004 | aktueller Honeycomb-Anker |
| arXiv:2406.12076v4 | Upsilon / SA | 0.575 +/- 0.008 | aktueller Y2-Anker |
| arXiv:2406.12076v4 | Upsilon / WL | 0.576 +/- 0.003 | aktueller Y2-Anker |
| arXiv:2406.12076v4 | Upsilon_4 / SA | 0.551 +/- 0.011 | Diagnostik |
| arXiv:2406.12076v4 | Upsilon_4 / WL | 0.568 +/- 0.001 | Diagnostik |

**Quellenversions-Audit 2026-09-27 (#45):** Die zuvor hier gefuehrten
0.571(8)/0.560(9) aus arXiv:2406.14812v1 und die beta-konvertierten
0.5928/0.6116/0.5800 aus einer fruehen 2406.12076-Fassung sind fuer den
aktuellen Vergleich **superseded**. Sie bleiben nur in der Vertrags-Spec als
Lineage erhalten. Der aktuelle Ledger ist kein Min/Max-Akzeptanzband.

## Mess-Stand

**Neueste Werte** (je Flaeche, verzerrungsfreier Kernel): honeycomb 0.5661 +/- 0.0007
(Abschnitt *W4 v04*), triangular 1.4646 +/- 0.0016 und kagome 0.8151 +/- 0.0009
(Abschnitt *W5*). Die folgende Tabelle ist der **aeltere**
Stand (per Site, Wolff mit Stoppregel O2, kleine L) und bleibt als Lineage stehen.

| Gitter | aktueller interner Stand | externe Einordnung | Methode |
|---|---:|---|---|
| square | 0.8841 (Paar (16,32), -1.05% vs 0.8935) | V&V-Anker ~1% (nach edge_disp-Fix 2026-07-10; das fruehere +0.16% war Bug-Artefakt) | Sandvik-Paar / V&V, PHY028 |
| triangular | 1.4007 +/- 0.0081 | nahe 1.418 | Wolff + Weber-Minnhagen |
| honeycomb | 0.5917 CI[0.587,0.598] fuer Paar (24,48) | oberhalb der unteren Honeycomb-Anker, finite-size-sensitiv | Wolff + Sandvik-Paar / PHY032 |
| kagome | 0.8479 CI[0.8414,0.8507] | nahe rough estimate 0.825 | Wolff + WM-Fit / PHY033 |

**Audit-Hinweis 2026-07-10 (square-Familie):** Der Wrap-Bond-Vorzeichen-Bug
in `build_square_lattice` (PHY028, per Import auch PHY039/PHY040) hat
Upsilon auf dem Quadratgitter systematisch unterschaetzt; alle drei Module
wurden deterministisch (seed=42) neu gerechnet. Der PHY039-Y4-Dip liegt auf
den korrigierten Kurven AUSSERHALB des T-Fensters [0.85,0.95] (Dip-Gates
ehrlich FAIL; Fenster-Erweiterung = naechste Stufe). triangular/honeycomb/
kagome-Gitter waren nicht betroffen (Builder verifiziert). Details:
`spec/260710 PHI HEX code audit v01.md`.

PHY041 liefert fuer honeycomb mit Wang-Landau/1-t bei L<=24 die glatten Paarwerte:

| Paar | T_BKT |
|---|---:|
| (12,16) | 0.5951 |
| (12,24) | 0.6029 |
| (16,24) | 0.6087 |

Interpretation: Das ist ein **FINDING** zur Pipeline und zum kleinen-L-Verhalten, kein finaler T_BKT. Der Wert liegt im oberen Bereich des Referenzbands bzw. oberhalb der unteren Honeycomb-Anker. Die naechste Stufe (L=32/48 plus getrennte Upsilon_2-/Upsilon_4-FSS) ist mit PHY042 gelaufen (siehe unten).

## PHY042 — Voll-Lauf L=24/32/48 (Finding, kein Bestwert)

PHY042 fuehrt den PHY041-Kernel auf L=24/32/48 mit getrennten Upsilon_2-/Upsilon_4-FSS-Kanaelen und Multi-Walker-Systematik aus (L=24: 1 Walker; L=32/48: je 3). Gate-Log: `results/260707 PHY042 honeycomb wl-fss L24-32-48 gate report.json` (`overall_pass=True`, 9/9 Pipeline-Gates, Lauf 2026-07-06, ~3498 s wall, `master_seed=42`, `lnf_final=1e-5`). Die Pipeline-Gates pruefen **Integritaet, nicht Physik-Wahrheit**; der Physik-Befund ist ein FINDING.

| Gate / Diagnostik | Wert |
|---|---|
| A: aligned `Upsilon_2(0) = 3/4 J` exakt | PASS |
| max. kanonisches Rand-Leak | 1.6e-10 |
| max. unbesetzte kanonische Masse in-Domaene | 1.9e-10 |
| Validitaets-Domaene `T_max` (Walker-Spread < 0.04) | L24: **nicht gemessen** (1 Walker; der JSON-Wert 0.67 ist das W4-Erratum, siehe unten), L32: 0.60, L48: 0.585 |

Upsilon_2-Paar-Schaetzer (C-eliminiert, Mittel-Kurven), Einordnung **nur relativ zum Referenzband**:

| Paar | T_BKT | belastbar? |
|---|---:|---|
| (24,32) | 0.5875 | **bedingt** — in der L32-Domaene; fuer L24 ist keine Spread-Domaene gemessen (1 Walker, W4-Erratum). Der Paar-Spread 0.013 erfasst nur die L32-Walker |
| (24,48) | 0.5898 | **nein** — NR-PHY042-02 |
| (32,48) | 0.5916 | **nein** — NR-PHY042-02 |

Ehrliche Grenzen:

- **Kein neuer Bestwert / kein finaler T_BKT-Claim.** L=48 bleibt endlich; die Walker-Systematik misst nur den Sampler (g(E)-Bias), nicht den finite-size-Bias. Ein neuer Bestwert braucht Cross-Family-Review.
- **NR-PHY042-02:** Die Paare (24,48) und (32,48) crossen ausserhalb der gemeinsamen Validitaets-Domaene und sind bei diesem Statistik-Budget nicht belastbar (Walker-Spread 0.033 bzw. 0.039 in T_BKT vs. 0.013 fuer das Paar (24,32), dessen Spread nur die L32-Walker erfasst).
- **NR-PHY042-03:** Der Upsilon_4-Dip ist bei L in {32,48} nicht walker-robust (L=24 robust bei T=0.65; L=32/48 walker-abhaengig). Upsilon_4-FSS oberhalb L=24 braucht mehr Produktion.

## PHY043 — Konventionsfreier Quercheck triangular (Audit O1; Finding, kein Bestwert)

Audit-Punkt O1 fragt, ob die per-Site-Normierung auf triangular
(Flaeche/Site = sqrt(3)/2 < 1) das Helicity-Crossing im Limes nach UNTEN
verschiebt — der interne per-Site-Wert 1.4007 liegt -1.22% unter der
Referenz 1.418, konsistent mit genau so einem Restbias. PHY043 misst
deshalb NORMIERUNGSFREIE Observablen (Binder U4, Korrelations-Ratio
xi_2/L aus dem Strukturfaktor) auf L=9/13/19/25 mit derselben
Wolff-Pipeline (8 Seeds, 800 Messungen, T=1.36..1.70, seed=42; Gate-Log:
`results/260808 PHY043 triangular convention-free crossing report.txt`,
OVERALL PASS 6/6, ~688 s).

Ergebnis (vorab festgelegter Interpretations-Vertrag, Spec §6):

- Alle xi_2/L-Splay-Temperaturen (persistenter 2-sigma-Splay) liegen bei
  T = 1.50..1.60, die U4-Splays bei 1.60..1.64 — durchweg OBERHALB von
  1.41; die Merge-Region (kritische Phase) ist bis dorthin intakt.
- KEIN Splay-Beginn unterhalb von 1.40: die konventionsfreien Signaturen
  stuetzen die Hypothese NICHT, das wahre T_BKT laege beim per-Site-Wert
  1.4007 oder darunter — qualitativ konsistent mit der Referenz-Lage.
- Adjacent-Crossings im Merge-Bereich sind ueberwiegend < 2 sigma
  (Rauschen, ehrlich mit Flanken-Signifikanz berichtet).
- **Grenze PHY043 (kein NR-Label, Power unbewertet):** Splay-Temperaturen sind obere Schranken der
  Merge-Region und driften logarithmisch. Ob dieses Budget (8 Seeds, L=25)
  1.4007 und 1.418 auf 1% trennt, ist UNBEWERTET -- es gibt keine
  Power-Analyse dafuer (Power-Vertrag der PHY043-Methoden-Spec). O1 bleibt formal
  offen; naechster Pfad ist der Konventions-Nachweis je Referenz in
  SOURCES.md. Kein per-Site-Code-Fix ohne diesen Nachweis.

## Methodische Kernformeln

```text
H = -J * sum_<ij> cos(theta_i - theta_j)
T = 1 / beta
sigma_T = sigma_beta / beta^2
Upsilon(T_BKT) = 2 T_BKT / pi
Upsilon(T_BKT,L) = (2 T_BKT / pi) * (1 + 1 / (2 ln L + C))
A(E -> E') = min(1, g(E) / g(E'))
accept if log(u) <= log_g(E) - log_g(E')
w_T(E) = g(E) * exp(-E/T)
leak(T) = sum_edge w_T(E) / sum_all w_T(E)
```

## Reproduzieren

```bash
pytest -m "not slow"
pytest
python "src/260607 PHY032 honeycomb wm-logfit bootstrap v01.py"
python "src/260616 PHY040 wang-landau entropic helicity v01.py"
python "src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py"
python "src/260706 PHY042 honeycomb wl fss v01.py"
python "src/260808 PHY043 triangular convention-free crossing v01.py"
```

CI prueft Lint, Compile und schnelle Korrektheits-Gates. Slow-Messlaeufe bleiben lokal.

## Struktur

```text
src/        Engines + Experiment-Code
spec/       Specs, Theorie, Audits
results/    Gate-Logs, Reports, Negativ-Results
tests/      schnelle Gates + slow Mess-Smokes
archive/    Vorgaenger-Versionen
SOURCES.md  Provenance / SHA-256
```

## W4-Haertung 2026-09-27 (Issue #45)

Vor jeder Honeycomb-Grossproduktion gilt jetzt
`spec/260927 PHI HEX w4 preregistration v01.md`: Ein-Walker-Spread ist
`unmeasured` statt 0, W4 braucht mindestens 3 Walker je verwendeter
L-Groesse, und L=64 wird zuerst mit `PHY044` als Kosten-/Konvergenzkalibrierung
(2 WL/1-t-Walker + kanonischer Wolff-Quercheck) gefahren.
Der historische PHY042-JSON bleibt unveraendert; sein
`domain_tmax_spread004["24"]=0.67` ist als Daten-Semantik-Erratum
dokumentiert und darf nicht als gemessene Spread-Domaene gelesen werden.

## Supersession #50/#52/#54 (2026-11-19): O1-Evidenz, W4 v02, W4 v03, PHY051

Die nicht durch #51/#74 ersetzten Teile der PRs #50 (`21b51d1`), #52
(`c92d322`) und #54 (`8c92301`) sind byte-identisch uebernommen (Liste
"uebernommen / bewusst nicht + Grund" im PR-Text). PHY041/042/043 bleiben auf
dem Stand von #51/#74; PHY042 hat nur einen additiven Legacy-Block fuer
PHY044-WL erhalten. Vorregistrierungen sind nur ueber ihre Original-Commits
als "vor den Daten" belegt: `768fb19` (W4 v01, #50), `82e2738` (O1-Entscheid +
W4 v02, #50), `994fdf9` (PHY051, #54).

**PHY044 traegt zwei Module (Alias-Tabelle, keine Umnummerierung).** Die
Vorregistrierungen und gepinnten Reports nennen "PHY044"; Umbenennen wuerde
deren Bezuege brechen.

| Alias | Datei | Rolle |
|---|---|---|
| PHY044-WL | `src/260926 PHY044 honeycomb wl calibration v01.py` | blinde WL-Kalibrierung K1-K3 + bit-identischer Numba-Kernel; gelaufen (`results/260926 PHY044 ... report.*`); W4-Konstanten der #50-Prereg v01 |
| PHY044-W4 | `src/260927 PHY044 honeycomb w4 calibration v01.py` | Kalibrier-Runner der main-Prereg `spec/260927 ... w4 preregistration v01.md`; noch kein Report |

**Welche W4-Vorregistrierung gilt.** Vertrag fuer W4 ist
`spec/260927 PHI HEX w4 preregistration v01.md` (main; Ledger statt
Min/Max-Band, >= 3 WL-Walker je L). Die #50-Specs `spec/260926 ... w4
honeycomb preregistration v01.md`/`v02.md` sind Lineage des tatsaechlich
gelaufenen W4-v02; ihr Band B = [0.560, 0.580] stammt aus heute
**superseded** Kanaelen (Ledger oben) und ist nur noch historisch
(`tests/test_phy044_wl_calibration.py` prueft das).

**W4 v02 (PHY046) — FINDING unter eigener Prereg v02, kein W4-Ergebnis nach
main-Vertrag.** Wolff, Upsilon pro Flaeche, L = 32..256, 8 Seeds:
T_W4 = 0.5649, sigma_tot = 0.0040, Verdikt gegen das historische Band B:
CONSISTENT. Post hoc (nicht vorregistriert) gegen den aktuellen Ledger
gelesen liegt der Wert 1.2-1.9 % unter den Ledger-Ankern 0.572-0.576
(gegen den normierungsfreien Okabe/Otsuka-Wert 0.573: 1.4 %); das ist eine
offene Diskrepanz, keine Bestaetigung. Interpretationsnote in der #52-Fassung
(`results/260926 PHY046 W4 v02 interpretation note.md`): die fruehere
Hypothese "Literatur ist per Site" ist dort fuer PTEP und de Andrade v4
primaertextlich verworfen. PHY047 (Neuauswertung committeter Daten pro
Flaeche) und PHY048 (square-V&V der v02-Pipeline, **post hoc**) gehoeren dazu.

**Audit O1 (Helicity-Normierung im NK-Kriterium) — formal weiterhin OFFEN.**
Die Spec `spec/260926 PHI HEX O1 helicity normalization decision v01.md`
(#50) und PHY045 sprechen fuer "pro Flaeche"; dieses README fuehrt O1 trotzdem
nicht als entschieden, solange kein Cross-Family-Review vorliegt. Die
Beleglage mit ihren Grenzen:

- PHY045 Teil B (eta gegen Upsilon, Wolff): per Site auf triangular/
  honeycomb/kagome mit z = -30.2 / +53.8 / +22.3 verworfen, pro Flaeche
  z = -0.25 / -1.83 / -0.41. **Grenzen:** die Gate-Schwellen wurden post hoc
  gesetzt (Report: "Schwellen post-hoc"); die square-Kontrolle trifft R = 1
  nur auf 0.9885(31) (z = -3.7), also ~1.2 % Pipeline-Systematik.
- PHY051 triangular (vorregistriert, #54): pro Flaeche T_P = 1.4635, z = -0.26
  gegen die HT-Reihe 1.4654(17); per Site 1.4160 (z = -3.36). Das ist der
  staerkste normierungsfreie Einzelbeleg.
- PHY051 kagome: pro Flaeche 0.8155 (z = -2.31), per Site 0.8318 (z = +0.79)
  gegen Okabe/Otsuka 0.825 "rough estimate" **ohne** Fehlerbalken (z nur mit
  eigener Unsicherheit) - diskriminiert nicht.
- PHY051s eigenes vorregistriertes O1-Label ist in **beiden** Reports
  `NEGATIVE_RESULT` (per-Site-Kanal S2). Formal entscheidet PHY051 O1 also nicht.
- Normierungs-Provenienz der Referenzen: Nachtrag 2026-11-19 in
  `spec/260703 ... conventions audit v01.md` (beide Helicity-Familien
  normieren mit `4/(3 sqrt(3))`, d.h. pro Flaeche).
- Offen: ob die gemeinsame Unterschaetzung pro Flaeche (honeycomb ~1.4 %,
  kagome ~1.2 %, square-Kontrolle ~1.2 %) eine Pipeline-Systematik ist. Genau
  das soll W4 v03 normierungsfrei pruefen.

Bis zum Entscheid gilt der Abschnitt *Konvention: Helicity-Modulus per Site*
oben unveraendert; der core-v2-Docstring aus #50 ("per Site falsifiziert")
ist deshalb **nicht** uebernommen.

**W4 v03 (#52) — Engine ohne Produktionsdaten.**
`spec/260927 ... preregistration v03 correlation-ratio.md` + `v03a fss
estimator hardening.md`: normierungsfreier Diskriminator
R_L = <g(L/2)>/<g(L/4)> (Methode wie Okabe/Otsuka). PHY049 ist die
Mess-/Preflight-Engine (Checkpoint/Resume, VAL-BIT), PHY050 der
deterministische Recovery-Gate auf **synthetischen** Daten
(`results/260928 PHY050 deterministic G4 gate.json`, Physik-Interpretation
ausdruecklich false). Es gibt noch keinen W4-v03-Messwert.

**PHY052 - Mixing-Pilot vor der W4-v03-Produktion (vorregistriert 2026-11-21).**
Roadmap-Gate aus dem Cross-Family-Audit vom 2026-10-04: W4 v03 startet jede
Kette geordnet; ein gemeinsamer Thermalisierungs-Bias waere zwischen den Ketten
unsichtbar. PHY052 faehrt 9 Zellen (L 48/96/192 x T 0.560/0.575/0.595) mit je
2 geordneten und 2 zufaelligen Starts und eigenen Seeds und prueft rhat <= 1.01,
ess_bulk >= 400 (Stan-`posterior`-Definitionen, gegen ArviZ validiert) und den
Zweistart-Test kalt gegen heiss (|z| <= 3.5). Nur bei PASS und gruenem
PHY049-Preflight darf die Produktion starten
(`spec/261121 PHI HEX phy052 w4 v03 mixing pilot preregistration v01.md`).
Ergebnis 2026-11-21: **MIXING_PILOT_PASS** in allen 9 Zellen (rhat max 1.0019, ess_bulk min 4314, |z kalt-heiss| max 1.34; tau_int <= 1.85 Sweeps -> 1000 Thermalisierungs-Sweeps > 539 tau_int; Bias-Aufloesung des Zweistart-Tests in R: 0.0093..0.0112 (3.5 SE); Wall 273 s).
Grenze: der Zweistart-Test loest Bias erst ab ~0.01 in R auf; er schliesst grobe
Thermalisierungsfehler aus, nicht kleine. Die W4-v03-Produktion laeuft ueber den
Runner PHY053 (Freigabe -> PHY049 -> PHY050).

**W4 v03 gemessen (2026-11-21): INCONCLUSIVE - Negativ-Resultat NR-PHY049-01.**
Produktion vollstaendig (1740/1740, 3.46 h, G0 und G4 bestanden). Der
vorregistrierte Primaer-Collapse ist nicht quotierbar: Profilbreite 0.015 > 0.012
(akzeptierte T0 0.566..0.581, bis an die obere Suchgrenze 0.582). Damit gibt es
**keinen** W4-v03-T_BKT und keine Diskriminierung zwischen der W4-v02-Lage und der
Literatur-Lage. Nachtraeglich, nicht entscheidend: Minimum bei 0.5753; persistenter
Splay der R_L-Kurven ab T ~ 0.590..0.600. Gate-Logs:
`results/261121 PHY053 w4 v03 production adjudication report.*`,
`results/261121 PHY053 w4 v03 post-hoc collapse diagnostic.*`.

**PHY051 (#54) mit eingebauten Codex-Befunden.** Die sieben offenen
Codex-Befunde von #54 sind eingebaut (Plan-Pruefung der Eingabe,
O1-Label nur bei bestandenen Gates, Jackknife fail-closed, BLAS erzwungen,
Vollvergleich des regenerierten Reports, SOURCES-Korrekturzeile zum
nicht gemessenen Lauf-Intervall). Beide committeten Reports regenerieren
damit unveraendert.

**Codex-Review am Supersession-PR #75 (2026-11-19) eingebaut.** Sechs Befunde
(2x P1, 4x P2), alle an der W4-Linie PHY044-WL..PHY050, kein Messlauf:
BLAS-Pin erzwungen statt `setdefault` (PHY044-WL/045/046/048); der
PHY045-Numba-Kernel wird nur noch nach bestandenem Bit-Identitaets-Vergleich
mit dem Python-Kernel herausgegeben (`production_run_backend`, gilt fuer
PHY045/046/048/051); PHY046: Jackknife fail-closed, Budget-Stop S0 in
Produktion und Verdikt, v2/v3 an die registrierten Paare gebunden;
PHY049/PHY050: der honeycomb-Builder PHY031 steht im Provenienz-Fingerprint.
Die committeten PHY046- und PHY048-Reports regenerieren unter dem gehaerteten
Code unveraendert (JSON rel 1e-9, PHY046-Text bytegleich) - das W4-v02-FINDING
aendert sich nicht. Tests: `tests/test_codex75_review_findings.py`.
Selbstpruefung am selben Tag: der parallele Pfad von PHY045/046/048 brach
unter Python 3.14 (Standard `forkserver`) mit `BrokenProcessPool` ab und war
ungetestet - behoben ueber `PHY045.job_pool` (gilt auch fuer PHY049 und
PHY044-WL), parallel und sequenziell sind bitgleich getestet.

## W4 v04 (2026-12-23): T_BKT honeycomb, Audit O2

**Audit O2 - die alte Wolff-Stoppregel verzerrt.** Alle aelteren Wolff-Module messen,
sobald eine Zielzahl Spins geflippt ist. Der Messzeitpunkt haengt damit an der
Clustergroesse. Am exakt loesbaren XY-Ring liegt die Regel bis z = +350 daneben, eine
feste Clusterzahl liegt innerhalb der Fehler; in 2D (L = 16) ist Upsilon/T um 0.3 bis
0.5 % zu gross. Beim Verhaeltnis G(L/2)/G(L/4) **waechst** der Fehler mit L (bis +0.038 in
X bei L = 192), deshalb sind die Rohdaten von W4 v03 fuer eine T_BKT-Lage unbrauchbar.
Spec: `spec/261223 PHI HEX O2 wolff stopping rule v01.md`; Gate-Logs PHY055, PHY058.

**Ergebnis (vorregistriert in `869b960`, vor den Daten): T_BKT = 0.5661 +/- 0.0007**
(stat 0.0001, Varianten 0.0004, Kontrolle 0.0006), L = 48 bis 240 im Fit, chi2/dof 1.20,
alle Gates G0 bis G7 PASS, Verdikt **LOW_POSITION** (T + 2 sigma < 0.570).
Gate-Log: `results/261223 PHY057 w4 v04 adjudication report.{json,txt}`.

Einordnung im Referenzband (Quellen und Konventionen siehe Tabelle oben):

| Quelle | Kanal | T | Abstand / komb. Fehler |
|---|---|---:|---:|
| W4 v02 (intern, Stoppregel O2) | Upsilon je Flaeche | 0.5649 +/- 0.0040 | +0.3 |
| HT-Reihe, Konvention erschlossen | Reihe | 0.5675 +/- 0.0013 | -1.0 |
| Jiang, PTEP 2024 103A02 | NN | 0.572 +/- 0.003 | -1.9 |
| Jiang, PTEP 2024 103A02 (nicht im registrierten Vergleich) | Helicity | 0.576 +/- 0.004 | -2.4 |
| arXiv:2406.12076v4 | Upsilon / WL | 0.576 +/- 0.003 | -3.2 |
| arXiv:2406.12076v4 | Upsilon / SA | 0.575 +/- 0.008 | -1.1 |

Kontrolle mit gleichem Kernel und Schaetzer: Quadratgitter 0.8920 statt 0.8929 (-0.10 %),
voll als Fehler gezaehlt. **Nachtraeglich, nicht vorregistriert (PHY058):** Matching gegen
das Quadratgitter 0.5658 bis 0.5661; hoeherer Term im Fluss 0.5664 bis 0.5665; Neu-Fit der
alten Upsilon-Daten honeycomb 0.5666, triangular 1.4651 (Hochtemperaturreihe 1.4654),
square 0.8925, kagome 0.8153.

**Grenzen.** (1) Finding, kein Bestwert: Cross-Family-Review fehlt. (2) Die Messung war
nicht blind, erwartet war rund 0.566 (Spec Abschnitt 2). (3) LOW_POSITION sagt nichts ueber
Fehler in publizierten Arbeiten; warum sie hoeher liegen, ist nicht geklaert (ein Hinweis
steht unter *W5*). (4) Triangular und kagome sind hier nur Neu-Fits alter, leicht verzerrter
Daten; neu gemessen in *W5*. (5) X_R und X_Upsilon
unterscheiden sich um -0.007 (honeycomb) und -0.010 (Quadratgitter); vermutlich Vortexterme hoeherer Ordnung,
nicht bewiesen.

Eingecheckte Evidenz nachrechnen (kein Messlauf):

```bash
python "src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py" control --analyse-only
python "src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py" honeycomb --analyse-only
python "src/261223 PHY057 w4 v04 adjudication v01.py"
python "src/261223 PHY058 post-hoc O2 impact and legacy refit v01.py"
```

Ohne `--analyse-only` nimmt PHY056 den vorhandenen Checkpoint wieder auf und bricht bei
anderer Provenienz ab ("checkpoint provenance mismatch"). Beim eingecheckten
Kontrollprodukt ist das immer so (Schaetzerdateien Stand `238f44c`, Messkernel gleich).
**Neu messen** darum nur in einem getrennten Checkout, die Evidenz hier bleibt unberuehrt:

```bash
git worktree add ../phi-hex-remeasure HEAD
cd ../phi-hex-remeasure
rm results/261223\ PHY056\ *production.json      # nur im neuen Checkout
python "src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py" control    # rund 0.5 h
python "src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py" honeycomb  # rund 1.3 h
# Audit O2, rund 7 min. Ohne --scale 4 wuerde der Report durch einen Lauf mit kleinerer
# Statistik ersetzt; mit --scale 4 nur Bildschirmausgabe.
python "src/261223 PHY055 wolff stopping-rule audit v01.py" --scale 4
```

PHY031, PHY045, PHY054, PHY055, PHY056 und die v04-Spec sind per SHA-256 an das Produkt
gebunden: jede Aenderung laesst G0/G2 fallen. Korrekturen kommen als neue Datei.

## W5 (2026-12-24): T_BKT triangular und kagome

Vertrag: `spec/261224 PHI HEX w5 triangular kagome preregistration v01.md`. Gate-Log:
`results/261224 PHY059 w5 adjudication report.{json,txt}`. Gleicher Kernel und Schaetzer wie
W4 v04; Messung, Schaetzer und Adjudikation stehen diesmal alle im `FINGERPRINT`.

| Gitter | T_BKT | stat / Varianten / Kontrolle | chi2/dof | Verdikt | Gates |
|---|---:|---:|---:|---|---|
| triangular | 1.4646 +/- 0.0016 | 0.00015 / 0.00057 / 0.00152 | 0.90 | HIGH_POSITION (> 1.440) | G0 bis G7 PASS |
| kagome | 0.8151 +/- 0.0009 | 0.00009 / 0.00027 / 0.00084 | 0.98 | LOW_POSITION (< 0.825) | G0 bis G7 PASS |

| Vergleich | Wert | Abstand |
|---|---:|---:|
| triangular, Hochtemperaturreihe arXiv:0806.1496 | 1.4654 +/- 0.0017 | z = -0.3, **EXTERNAL_CONSISTENT** |
| triangular, MC arXiv:1010.3075 | 1.4635 +/- 0.0013 | z = +0.5 |
| triangular, Sorokin (zitiert in arXiv:2305.00651) | 1.418 +/- 0.002 | z = +18 |
| kagome, arXiv:2501.07388 ("rough estimate") | 0.825, ohne Fehler | -1.2 % |

Die Hochtemperaturreihe kommt ohne Monte Carlo, Torus und Upsilon aus. Sie ist damit eine
Aussenprobe der Methode, die auch W4 v04 traegt. Normierungsfrei bestaetigt ist auf beiden
Gittern Upsilon je Flaeche (Abweichung -0.010 und -0.008, Quadratgitter -0.010); je Site
liegt sie bei +0.148 und -0.167.

**Explorativ (PHY060, kein Verdikt):** Uebliche Rezepte liegen auf unseren eigenen Daten zu
hoch. Der rohe Schnittpunkt mit 2T/pi liegt beim groessten L um +1.6 bis +1.7 % ueber T_BKT
(alle vier Gitter, auch das bekannte Quadratgitter), die Extrapolation mit 1/ln^2 L auf den
drei anderen um +0.3 bis +0.6 %. Das ist die Richtung und Groesse, um die publizierte
honeycomb-Werte hoeher liegen; ein Nachweis fuer einzelne Arbeiten ist es nicht. **Nicht
bestaetigt:** die vor den Daten notierte Hypothese, die per-Site-Normierung erzeuge 1.418.
Sie zieht den Wert nach unten, aber nur auf 1.431 bis 1.439.

**Grenzen.** (1) Findings, keine Bestwerte: Cross-Family-Review fehlt. (2) Nicht blind,
erwartet waren 1.465 und 0.815 (Spec Abschnitt 2). (3) Der Fehler wird von der Kontrolle
bestimmt (0.10 %), und die ist dieselbe wie in W4 v04: die drei Werte sind darin korreliert.
(4) Literaturwerte aus Such-Auszuegen, nicht aus Volltexten. (5) Fuer kagome gibt es keine
externe Referenz mit Fehlerangabe. (6) Laege triangular unter 1.4216, also auch bei 1.418,
wuerde PHY059 abbrechen statt LOW_POSITION zu melden (Matching-Fenster und per-Site-Zeile
ohne genug Temperaturen). Die Resultate betrifft das nicht; der Code ist an die Daten
gebunden und bleibt so. Fuer den naechsten Lauf: T-Gitter tiefer beginnen.

```bash
python "src/261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py" adjudicate  # < 1 min
python "src/261224 PHY060 naive crossing bias diagnostic v01.py"
```

Neu messen (`triangular` rund 1.3 h, `kagome` rund 1.4 h, 4 Kerne) nur in einem eigenen
Checkout ohne die eingecheckten Produkte, wie bei W4 v04. PHY059, PHY033, PHY058 und die
W5-Spec sind ab jetzt ebenfalls per SHA-256 gebunden.

**Naechste Schritte:** Cross-Family-Review von W4 v04 und W5; Kontrolle mit mehr Statistik und
groesserem L neu messen (sie begrenzt den Fehler aller drei Werte); Volltexte der
honeycomb-Arbeiten auf Gittergroessen und Fit-Form pruefen.

## Naechste Stufe nach PHY043 + Review-Nachtrag 2026-08-08

> Historische Liste. Punkt 5 (O1) ist fuer den Code entschieden (je Flaeche, siehe oben);
> offen bleibt der Konventions-Nachweis je zitierter Referenz. Punkt 6 ist durch O2 ueberholt:
> kein Re-Run mit dem alten Sweep.


1. Mehr Produktions-Statistik, damit die Crossings (24,48)/(32,48) in-Domaene und belastbar werden (NR-PHY042-02 aufloesen).
2. Walker-robuster Upsilon_4-Dip fuer L>=32 (NR-PHY042-03 aufloesen), dann Dip-FSS Richtung T_BKT.
3. Kein T_BKT-Bestwert-Claim ohne Cross-Family-Review.
4. Square-V&V-Re-Baseline: mehr Statistik/groessere L, damit das 1%-Gate wieder belastbar bindet; PHY039-Dip-Fenster erweitern (Audit O-Punkte).
5. O1 abschliessen: der MC-Quercheck-Teil ist mit PHY043 gelaufen (qualitativ konsistent mit Referenz-Lage; 1%-Diskriminierung unbewertet, keine Power-Analyse, daher kein NR-Label); offen bleibt der Konventions-Nachweis je zitierter Referenz (per-Spin vs per-Flaeche) in SOURCES.md. Bis dahin kein per-Site-Code-Fix.
6. Re-Run PHY030v02/PHY032/PHY033 mit Pol-Guard bei der naechsten Produktions-Runde (Audit-Punkt O4).
7. Bei Neu-Produktion PHY040: L in den WL-Stream aufnehmen (O8) und PHY039 auf ungebuchte Stream-Basis 800+ heben (O3).

## Zitieren

Die Zitier-Metadaten stehen in [`CITATION.cff`](CITATION.cff). GitHub zeigt
daraus rechts in der Seitenleiste den Eintrag **"Cite this repository"** mit
APA- und BibTeX-Text. Bitte die verwendete Version bzw. den Commit-SHA mit
angeben, weil sich der Mess-Stand zwischen Releases aendert. Wie oben gesagt:
eine Zahl aus diesem README ist nur zusammen mit ihrer Spec in `spec/` und
ihrem Lauf in `results/` zitierfaehig.

---
*Coworker Research / Coworkerz | Repo-Anlage 2026-06-04 nach arbeitsschablone_forschungs-repo-anlage*
