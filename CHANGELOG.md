# Changelog — Phi-Hex

Alle nennenswerten Aenderungen an Konventionen, Engine und Mess-Stand.
Format lose an Keep-a-Changelog angelehnt.

## [2026-12-24] W5: T_BKT triangular 1.4646(16), kagome 0.8151(9)

Vorregistriert in `f492583`, Produktion 2 x 1248 Zeilen, Wall 4526 s und 4917 s, Adjudikation
durch PHY059: triangular **HIGH_POSITION**, kagome **LOW_POSITION**, je G0 bis G7 PASS.
Findings, keine Bestwerte.

### Added
- PHY059 (Gitter, Messung, Schaetzer, Adjudikation; alles im `FINGERPRINT`), Geometrie-Audit,
  Spec W5, Tests `test_phy059_w5.py`, `test_phy059_w5_products.py`.
- PHY060 (explorativ: Versatz ueblicher Helicity-Rezepte), Test `test_phy060_naive_crossing.py`.

### Findings
- Aussenprobe: triangular trifft die Hochtemperaturreihe 1.4654(17) mit z = -0.33.
- Upsilon je Flaeche auf beiden Gittern normierungsfrei bestaetigt.
- **Negativ:** die per-Site-Normierung erklaert 1.418 nicht (sie gibt 1.431 bis 1.439).

### Offengelegt
- Der Prereg-Commit entstand vor dem Messbeginn, der erste Push schlug aber fehl; auf GitHub
  lag er erst rund 10 s nach Start. Erster Datenblock fertig nach 156 s.
- Vor den Daten behoben: das Matching aus PHY058 war am Rand des T-Gitters bis 0.45 % falsch
  (synthetisch, honeycomb-Wert unveraendert); tief ungeordnete Zellen brachen die Umkehrung ab.
- Codex-Befund #86, bestaetigt: die Adjudikation bricht ab, wenn triangular unter 1.4216 laege
  (Matching ohne 5. Temperatur; dazu die diagnostische per-Site-Zeile bei 1.418). Der eigene
  Test mit 1.4235 lag knapp darueber. Fail-closed und ohne Wirkung auf die Resultate (je 7
  Temperaturen im Fenster); PHY059 bleibt eingefroren, ein Test haelt die Grenze fest.
- Honeycomb- und Quadratgitter-Teil von PHY060 lief vor, der triangular/kagome-Teil nach der
  Adjudikation.

### Belege
- Gesamtlauf `pytest -m "not slow"` 2026-12-24 UTC (in vier Teilen): 595 PASS, 4 deselected;
  danach ein Test ergaenzt, `test_phy059_w5_products.py` 4/4 PASS.

## [2026-12-23] W4 v04: T_BKT honeycomb 0.5661(7), Audit O2 Wolff-Stoppregel

Vorregistriert in `869b960` (vor den Daten), Produktion 1248/1248 Zeilen, Wall 4710 s,
Adjudikation durch PHY057: **LOW_POSITION**, G0 bis G7 PASS. Finding, kein Bestwert.

### Added
- PHY054 (Gauss-Torus-Referenzen, RG-Fluss-Schaetzer), PHY055 (Audit O2, Kernel mit fester
  Clusterzahl), PHY056 (Kampagnen Kontrolle/honeycomb), PHY057 (Adjudikation), PHY058
  (nachtraeglich: O2-Wirkung je L, Neu-Fits, Matching, hoeherer Fluss-Term).
- Specs O2 und W4 v04; Tests `test_phy054_057_w4_v04.py`,
  `test_phy058_posthoc_and_o2_guard.py` (Waechter: kein neues Modul mit der alten Regel).

### Findings
- **O2:** Messen nach "genug geflippte Spins" verzerrt. W4-v03-Ratio-Daten: Fehler in X
  waechst von +0.003 (L=48) auf +0.038 (L=192); mit fester Clusterzahl kein Anwachsen.
  NR-PHY049-01 bleibt als Lauf-Ergebnis stehen, die Rohdaten sind superseded.
- **O1 honeycomb:** normierungsfrei bestaetigt, Upsilon je Flaeche (per Site 0.33 daneben).

### Offengelegt (Abweichungen und Schwaechen)
- Audit O2: erster Lauf (scale=1) verfehlte ein Gate knapp (z = 4.97 < 5); Schwelle
  unveraendert, Statistik vervierfacht.
- PHY057 fehlt im `FINGERPRINT`; Beleg ist die Git-Historie: seit `869b960` in `src/` und
  `spec/` nur PHY058 geaendert, bis die Adjudikation gelaufen war.
- PHY055-CLI: der Report wird nur bei `--scale 1` geschrieben, der eingecheckte stammt aus
  scale=4 (von Hand persistiert, im Report vermerkt). PHY055 ist eingefroren und bleibt
  unveraendert; ein Test sichert den Report.
- Teil (d) von PHY058 (hoeherer Fluss-Term) entstand NACH Sicht des Ergebnisses; Teil (c)
  nach Beginn der Produktion, aber vor Auswertung der Honeycomb-Daten. Beide nicht im Verdikt.

### Belege
- Gesamtlauf `pytest -m "not slow"` 2026-12-23 UTC: 565 PASS, 1 FAIL, 4 deselected. Der Fehler
  war das Doku-Gate `test_phy041_doc_drift.py` (Schreibweise der Referenztabelle im README);
  README korrigiert, Gate danach einzeln PASS.

## [2026-11-21] Zwei Codex-Befunde nach dem Merge von #75 behoben

Codex hat seine Review von #75 (Kopf `14c2e0b`) um 03:12 UTC abgeschlossen,
drei Minuten NACH dem Merge. Beide Befunde sind berechtigt und hier behoben;
auf #76 und #77 meldete Codex nichts. Kein Messlauf, keine neue Zahl.

### Fixed
- **P1 PHY051-Pool:** PHY051 baute einen eigenen fork-Pool, der auch auf
  macOS forkte und damit die Regel aus `PHY045.job_pool` umging (fork nach
  numpy-/System-Framework-Initialisierung ist dort nicht sicher). `_pool`
  delegiert jetzt an `PHY045.job_pool`. Die Luecke stammte aus der eigenen
  Arbeit (PHY051 war in #76 bewusst unveraendert geblieben). Die committeten
  PHY051-Reports regenerieren unveraendert; parallel und sequenziell sind
  unter erzwungenem forkserver bitgleich (Ende-zu-Ende-Test erweitert).
- **P2 PHY044-WL-Rezept:** `lnf_final` stand fest auf 1e-5, auch wenn nur die
  1e-6-Variante T_req erreichte; die WL-Kostenprojektion nutzte dann
  Baseline-Zeiten. Prod-Faktor und Toleranz kommen jetzt aus einer
  Variantentabelle, die WL-Projektion wird bei anderer Toleranz mit dem an L
  gemessenen Kostenverhaeltnis skaliert. Der committete PHY044-WL-Report ist
  nicht betroffen (gewaehlt war `prod_x4_lnf1e-5`, dort ist 1e-5 richtig).

### Belege
- Guard-Ruecknahme: drei Mutanten (alter PHY051-Pool, festes 1e-5, WL-Faktor
  entfernt) -> drei rot per Assertion.
- PHY044-WL, PHY051 stehen nicht im W4-v03-Fingerprint: das committete
  PHY049-Produkt bleibt auf diesem Checkout adjudizierbar (geprueft).

## [2026-11-21] W4 v03 gemessen: INCONCLUSIVE (NR-PHY049-01)

Erste PHY049-Produktion, exakt nach W4 v03/v03a, freigegeben durch PHY053
(PHY052-Pilot PASS + PHY049-Preflight), Kopf `1c2b873`. Produkt:
`results/260927 PHY049 honeycomb correlation-ratio production.json`
(1740/1740 Zeilen, COMPLETE, Wall 12446 s = 3.46 h << 24 h;
linux x86_64, py3.13.18, numpy 2.5.5, numba 0.68.1, Backend numba; BLAS 1 Thread; 4 Prozesse). Adjudikation nur durch
`PHY050.assess_production` (Runner PHY053):
`results/261121 PHY053 w4 v03 production adjudication report.{json,txt}`.

### Ergebnis (vorregistriert)
- **G0 Input: PASS**, G4 synthetische Recovery: PASS.
- **Primaer-Collapse nicht quotierbar** -> G5/G6 nicht auswertbar ->
  **INCONCLUSIVE**. Kein T_BKT, keine Diskriminierung zwischen H_A
  (W4-v02-Lage) und H_B (Literatur-Lage).
- **NR-PHY049-01 (Negativ-Resultat):** mit L <= 192 und 12 Seeds legt der
  normierungsfreie Correlation-Ratio-Collapse T_BKT nicht innerhalb der
  vorregistrierten Profilbreite 0.012 fest.

### Nachtraegliche Diagnostik (NICHT entscheidend)
`results/261121 PHY053 w4 v03 post-hoc collapse diagnostic.{json,txt}`,
nach Sicht der Adjudikation geschrieben, erklaert das Label, aendert es nicht:
- einziger Grund: Profilbreite 0.015 > 0.012. Score (0.66 <= 2.5) und
  Rand-Kriterium waeren erfuellt.
- akzeptierter T0-Bereich [0.566, 0.581] reicht an die obere Suchgrenze
  0.582 (v03a, vor Daten fixiert) -> die wahre Breite ist eher groesser.
- Lage des Minimums 0.5753 (c = 1.20) - ausdruecklich KEIN T_BKT-Schaetzer.
- Kontext: persistenter 2-sigma-Splay der R_L-Kurven je L-Paar bei
  T = 0.5900..0.6000; unterhalb ~0.57 liegen die Kurven innerhalb
  ~1e-3 aufeinander.

### Konsequenz
O1 bzw. die Spannung PHY046 (0.5649) gegen die Literatur-Lage bleibt
offen. Die Schwelle wird NICHT nachtraeglich gelockert. Ein naechster
Versuch braucht eine neue Vorregistrierung mit vorab gerechneter Power
(groessere L und/oder mehr Seeds, Suchbereich mit Rand oberhalb 0.582).

### Added
- `src/261121 PHY053 ...`: `posthoc_collapse_diagnostic` + CLI `posthoc`
  (gleiche Gitter wie PHY050, als post hoc / nicht entscheidend markiert).
- Tests: Bindung des Adjudikations-Reports an die Produkt-Bytes (SHA-256)
  und an den Pilot-Report; Label konsistent mit den Gates; Post-hoc-Report
  markiert und konsistent mit dem Fit.

## [2026-11-21] PHY052 Mixing-Pilot: MIXING_PILOT_PASS; PHY053 Runner

Pilot exakt nach der Vorregistrierung aus `a79c981` gerechnet (Linux,
py3.13, numba 0.68.1, BLAS 1 Thread, 4 Prozesse).
Report: `results/261121 PHY052 honeycomb correlation-ratio mixing pilot report.{json,txt}`.

### Ergebnis (Diagnostik, keine Physikzahl)
- **MIXING_PILOT_PASS**, alle 9 Zellen: rhat max 1.0019, ess_bulk min 4314, |z kalt-heiss| max 1.34; tau_int <= 1.85 Sweeps -> 1000 Thermalisierungs-Sweeps > 539 tau_int; Bias-Aufloesung des Zweistart-Tests in R: 0.0093..0.0112 (3.5 SE); Wall 273 s.
- Grenze, ehrlich: die Bias-Aufloesung des Zweistart-Tests (~0.01 in R)
  ist groesser als die Spreizung zwischen den L, um die es in W4 v03 geht
  (~0.006 bei T = 0.595). Der Pilot schliesst grobe Thermalisierungsfehler
  aus; das staerkere Argument ist tau_int: die Ketten vergessen ihren Start
  nach wenigen Sweeps, 1000 Sweeps sind ein Vielfaches davon.

### Added
- `src/261121 PHY053 w4 v03 release and adjudication runner v01.py`: reiner
  Runner ohne eigene Schwellen. `release` (Pilot-Entscheid aus den Zellen
  neu berechnet + nativer PHY049-Preflight), `produce` (PHY049 mit den
  vorregistrierten Defaults, Checkpoint/Resume), `adjudicate` (nur
  `PHY050.assess_production`, 1000 Bootstrap-Replikate, Gate-Log nach
  `results/`). Eigenes Modul, weil PHY045/049/050 im Provenienz-
  Fingerprint des Produkts stehen und nicht mehr geaendert werden duerfen.
- `tests/test_phy053_release_adjudication.py`: Freigabe nur mit PASS +
  Preflight, gefaelschtes PASS-Label ohne Zellen wird abgewiesen, Produktion
  startet ohne Freigabe nicht, Adjudikation = PHY050 unveraendert, Runner
  nicht im Fingerprint.

## [2026-11-21] PHY052: Mixing-Pilot vor W4 v03 vorregistriert (vor Daten)

Roadmap-Gate aus dem Cross-Family-Gesamtaudit vom 2026-10-04 (007acc2,
P1 6-8): vor der 5x29x12-Kampagne von PHY049 ein Pilot mit kalten und
heissen Starts; nur bei PASS darf PHY049 messen. Dieser Eintrag ist der
Pre-Data-Commit: Spec, Code und Tests, KEINE Pilotdaten.

### Added
- `spec/261121 PHI HEX phy052 w4 v03 mixing pilot preregistration v01.md`:
  9 Zellen (L 48/96/192 x T 0.560/0.575/0.595), 4 Ketten je Zelle
  (2 geordnet, 2 gleichverteilt zufaellig), 1000+4000 Sweeps wie W4 v03,
  Seeds 79M (Messung) / 89M (Start), disjunkt von der Produktion (49M).
  Gate je Zelle auf der Einflussreihe des Ratio-of-Means: rhat <= 1.01,
  ess_bulk >= 400, |z kalt-heiss| <= 3.5. Freigabe der Produktion nur bei
  PASS UND nativem PHY049-Preflight (5 Gates literal true).
- `src/261121 PHY052 ...`: Diagnostik als zeilengenaue Portierung von
  `stan-dev/posterior` (rhat = max(rank, folded) split-Rhat, ess_bulk mit
  Geyer initial-positive/monotone, improved estimate, Kappung). Kernel aus
  PHY049, VAL-BIT-gebunden; parallel ueber `PHY045.map_jobs`. PHY049/PHY050
  bleiben unveraendert (ihr Fingerprint ebenso).
- `tests/test_phy052_mixing_pilot.py` + `tests/data/phy052_arviz_golden.json`:
  Golden-Werte aus arviz-stats 1.3.3 (unabhaengige Implementierung) auf
  eingefrorenen RandomState-Daten, AR(1)-ESS-Orakel, Formel-Details,
  fail-closed, Kalt/heiss-Design mit Negativ- und Positivkontrolle,
  Entscheid/Freigabe, Mini-Lauf mit echtem Kernel.

### Korrekturen gegenueber dem Audit-Bundle (vor Daten)
- Normal-Score-Nenner: S + 1/4 (posterior `backtransform_ranks`:
  S - 2c + 1, c = 3/8). Das Bundle hatte S - 1/4 und bezeichnete das als
  Korrektur einer frueheren S + 1/4-Fassung - umgekehrt richtig.
- Autokovarianz biased (1/N) wie Geyer (1992) und posterior; das Bundle
  teilte durch N - k.
- Das Bundle importierte sein Diagnostik-Modul unter einem Namen, den es im
  Repo nicht gibt; es war in dieser Form nicht lauffaehig.
- Neu, aus einem synthetischen Selbsttest vor den Daten: rhat <= 1.01
  erkennt einen Versatz einer Kette erst ab ~0.3 sigma je Ziehung (0.15
  sigma -> 1.0027). Der klassische Zweistart-Test kalt gegen heiss in
  MCSE-Einheiten ist deshalb Gate, nicht nur Bericht.

### Validierung
- Herkunft Design: Drive-Datei `PhiHex_W4_v03_Audit_Hardening_v3_2026-10-04.zip`
  (007acc2/05_REVIEW_BUNDLE, ID 1TsvFmSn7i9WyXq-Ep-iflflXy_c1MIT-), SHA-256
  `003ce2d14c68dcdbd1aa0fef98bb896681f63d6aaaaf724f323d773edf02f708`; kein Code daraus uebernommen.
- Portierung gegen arviz-stats 1.3.3 auf 24 synthetischen Faellen (AR(1)
  rho -0.4..0.9, 2-8 Ketten, Versatz, Skala, Ties, schwere Raender): rhat
  identisch bis auf Rundung, ess_bulk rel. <= 1.5e-15. Einzige Abweichung
  1.2e-5 bei ungerader Kettenlaenge (posterior verwirft die mittlere
  Ziehung, ArviZ eine andere); im Pilot ist N = 4000.

## [2026-11-21] Codex-Review am Supersession-PR #75: 6 Befunde eingebaut

Review von Codex auf Kopf `1e21714` (2026-11-19): 2x P1, 4x P2, alle offen.
Kein Messlauf, keine neue Zahl; gepinnte Evidenz in `results/` ist
byte-unveraendert. Gestapelt auf dem #75-Kopf.

### Fixed
- **P1 BLAS-Pin (PHY044-WL, PHY045, PHY046, PHY048):** `os.environ[...] = "1"`
  statt `setdefault`. Ein vom Runner geerbtes `OPENBLAS_NUM_THREADS=8`
  ueberlebte vorher; ab L=64 aendert das die Aggregate bitweise und
  verfaelscht die Kalibrier-Wall-Zeiten (Befund #50). Damit erzwingen alle
  sechs Numba-Module den Pin.
- **P1 Numba-Backend ohne Bit-Identitaets-Gate (PHY045 -> 046/048/051):**
  `mc_point`, die Effizienzmessung und die `_job` von PHY046/048/051 waehlten
  `_nb_run` allein aus der Verfuegbarkeit von Numba. Neu:
  `backend_bit_identity()` vergleicht den vollen Kernel (Sweep + Messung +
  Lauf) bei gleichem Seed auf honeycomb (z=3) und triangular (z=6) bitweise
  (`tobytes`, endliche Werte verlangt); `production_run_backend()` gibt Numba
  nur danach heraus, gecacht je Interpreter (jeder Pool-Worker prueft seine
  Laufzeit). Faellt der Vergleich, wird abgebrochen - kein stiller Wechsel
  auf Python, der zwei Backends in einer Kampagne mischen wuerde.
  Gemessen 2026-11-21 (Linux, py3.13, numba 0.68.1, numpy 2.5.5):
  bitgleich auf allen vier Gittern.
- **P2 PHY046 Jackknife:** `_jk_se` verwarf fehlende Replikate und rechnete
  die SE aus den Ueberlebenden (sieben gleiche Werte + ein `None` ergaben
  sigma = 0). Jetzt `None`, sobald ein Replikat fehlt oder nicht endlich ist
  -> Regel S2 (wie PHY051).
- **P2 PHY046 Budget-Stop S0:** `W4V2_WALL_BUDGET_H` wurde nie gelesen.
  `produce` rechnet in ganzen L-Bloecken (groesstes L zuerst, wie bisher) und
  prueft das Budget zwischen den Bloecken; restliche L stehen als
  `unmeasured_L` (NaN) im Produkt. `analyse` zaehlt ein L nur als gemessen,
  wenn jeder (T, Seed)-Wert endlich ist, und gibt bei unvollstaendiger Leiter
  `NEGATIVE_RESULT` / Regel `S0` aus, bevor S1/S2/C/I greifen. Report und
  Text weisen den Stop aus.
- **P2 PHY046 Varianten v2/v3:** v3 war das letzte UEBERLEBENDE Crossing,
  nicht das registrierte Paar (128,256); kreuzte es nicht, lief (96,192) als
  "groesstes Paar" in sigma_FSS. Jetzt Nachschlagen ueber die Paar-Identitaet
  (`None`, wenn es nicht kreuzt). Derselbe Fehler bei v2 ("ohne das kleinste
  Paar" verwarf positionsweise) ist mitbehoben - von Codex nicht gemeldet.
- **P2 PHY049/PHY050 Fingerprint:** `src/260607 PHY031 ...` (honeycomb-
  Builder, an den `PHY045.build` delegiert) steht jetzt in beiden
  `_RUNTIME_SOURCE_PATHS`. Eine geaenderte Kantenreihenfolge haette sonst
  Resume und Adjudikation passiert. Das ist eine Verschaerfung von v03a
  Abschnitt 12 ("insbesondere ... PHY045/PHY049/PHY050"); die Spec-Dateien
  sind unveraendert (sie stehen selbst im Fingerprint). Es gibt keinen
  Produktions-Checkpoint, der dadurch ungueltig wuerde.

### Evidenz
- Die committeten Reports PHY046 (W4 v02) und PHY048 regenerieren aus ihren
  eigenen Daten unveraendert: JSON rel 1e-9 ueber alle committeten Felder,
  PHY046-Textreport bytegleich; neu sind nur `unmeasured_L`/`wall_budget_h`
  bzw. `ladder_used`/`ladder_complete`. Im committeten Lauf kreuzen alle fuenf
  Paare, alle acht Jackknife-Replikate existieren, Wall 2628 s << 24 h - keiner
  der drei PHY046-Fehler war dort wirksam. Das W4-v02-FINDING bleibt.
- `tests/test_codex75_review_findings.py`: 64 Tests. Diskriminierung gemessen
  (2026-11-21, py3.13): 24 Mutanten (je ein Guard zurueckgenommen) -> 24 rot,
  jeweils per Assertion.
- `tests/test_codex75_review_findings.py` deckt beide Runden (siehe unten).

### Selbstpruefung der eigenen Lieferung (zweite Runde, gleicher Tag)
Kritische Durchsicht des ersten Commits (`1443df0`) hat drei Luecken
gefunden; alle drei sind gemessen, behoben und mit Regression belegt.
- **S-1 Prozess-Pool unter Python 3.14 (gemessen, vorher nur vermutet):**
  seit 3.14 ist `forkserver` der POSIX-Standard. Dessen Kinder koennen ein
  per Kunstnamen geladenes Modul nicht importieren; `produce` von PHY046 und
  PHY048 sowie `part_b` von PHY045 brachen mit `BrokenProcessPool` ab
  (py3.14.6, 2 Worker), PHY051 nicht (eigener fork-Pool). Betroffen ist der
  programmatische Aufruf, nicht der CLI-Lauf (dort liegt der Job in
  `__main__`). Kein falsches Ergebnis, aber ein Absturz - und kein Test
  uebte bisher irgendeinen parallelen Pfad. Neu: `PHY045.job_pool` /
  `map_jobs` (fork explizit, wo es ihn gibt; sonst Standard-Kontext nur als
  gestartetes Skript; sonst sequenziell), benutzt von PHY045/046/048/049;
  PHY044-WL `_run_jobs` mit derselben Logik lokal. Anders als der
  PHY051-Pool bleibt ein CLI-Lauf unter Windows parallel. Test: frischer
  Interpreter mit erzwungenem `forkserver`, 2 Worker, jeder parallele Pfad
  bitgleich zum sequenziellen. PHY042 (`run_phy042`, nur CLI) und der
  PHY051-Pool sind unveraendert.
- **S-2 Nebenwirkung des VAL-BIT-Gates:** der Python-Kernel seedet den
  globalen numpy-RNG; das Gate (erster Commit) verstellte damit den
  RNG-Zustand des Aufrufers beim ersten Kernel-Zugriff. Jetzt wird der
  Zustand gesichert und wiederhergestellt, auch bei Fehlschlag.
- **S-3 Kernel im Produkt:** `PHY046.produce` prueft VAL-BIT im
  Elternprozess, bevor Rechenzeit fliesst, und schreibt `backend`
  ("numba"/"python") ins Produkt und in den Report. Der committete Lauf vom
  2026-09-26 traegt `None` - sein Kernel ist nicht protokolliert und wird
  nicht nachtraeglich behauptet.
- Korrektur einer eigenen Aussage: der erste PR-Text nannte den Pool-Punkt
  "nicht getestet, nur aus dem Code gelesen" und listete ihn als offen. Er
  ist jetzt gemessen und geschlossen.
- Nicht geaendert, bewusst: PHY048 hat weiter keinen Budget-Stop (post hoc,
  kein vorregistriertes Budget); die BLAS-Pins wirken nur, wenn numpy beim
  Modul-Import noch nicht geladen ist (CLI, Pool-Worker) - der Wolff-Kernel
  selbst ruft kein BLAS, betroffen sind Aggregate ab L=64 im WL-Pfad.

### Unabhaengige Review (dritte Runde, gleicher Tag)
Ein frischer Review-Agent ohne Kenntnis der eigenen Schlussfolgerungen hat
`1e21714..f30dc29` geprueft: kein Fehler, der eine committete Zahl aendert
oder ein Gate umgeht; die PHY051-Reports regenerieren bytegleich (vom Test
bisher nicht abgedeckt, hier von Hand gefahren). Vier Punkte, alle behoben:
- **Wirkungsloser Test:** der Frischprozess-Test zum BLAS-Pin pruefte den
  Endzustand. Fuer PHY046/PHY048 war er nicht diskriminierend, weil PHY045
  den Pin NACH deren numpy-Import nachtraeglich setzt (ein zurueckgedrehtes
  `setdefault` blieb gruen; nur der AST-Test fing es). Neu: eine Import-
  Sonde misst die Variablen im Moment des ersten numpy-Imports - nur dann
  liest OpenBLAS sie -, fuer alle sechs Numba-Module, mit Positivkontrolle.
- **fork auf macOS:** `job_pool` (und PHY044 `_run_jobs`) haetten auf macOS
  fork gewaehlt, das dort angeboten, aber nicht fork-sicher ist
  (Accelerate-BLAS der numpy-Wheels). fork jetzt nur unter Linux. Die
  Aussagen "jeder Pool-Worker prueft seine Laufzeit" bzw. "Pin wirkt im
  Pool-Worker" waren fuer fork falsch (Kinder erben Pin und VAL-BIT-Cache
  des Elternprozesses - gleicher Code, also korrekt, aber einmal geprueft);
  Docstrings und Kommentare korrigiert.
- **S0-Grenzfall dokumentiert und getestet:** ein Block, der innerhalb des
  Budgets beginnt, laeuft zu Ende und zaehlt, auch wenn er es
  ueberschreitet (Spec v02: nur "fehlende L" werden als nicht gemessen
  berichtet). PHY049 prueft mit `>=` und kann - anders als PHY046/051 - auch
  den ersten Block auslassen; das ist dort vorregistriert (v03a Abschnitt
  9) und bleibt.
- **v2-Waechter:** `len(Ls) >= 4` passte nicht mehr zur Bindung an das
  registrierte kleinste Paar; jetzt `len(keep) >= 3` (genug Punkte fuer den
  3-Parameter-Fit nach dem Weglassen). Kein Effekt auf committete Zahlen.
- Der Forkserver-Ende-zu-Ende-Test belegt jetzt, dass wirklich ein Pool lief
  (vorher waere er auf einer Plattform ohne fork leer durchgelaufen).

### Belege
- Die committeten Reports PHY046 und PHY048 regenerieren weiterhin
  unveraendert (Vollvergleich im Test).
- Diskriminierung gemessen (2026-11-21, py3.13): 32 Mutanten (je ein Guard
  zurueckgenommen, beide Runden) -> 32 rot, jeweils per Assertion.
- Verified 2026-11-21 (Linux, numba 0.68.1, numpy 2.5.5), volle CI-Matrix
  lokal: `pytest -m "not slow"` py3.12.3 / py3.13.18 / py3.14.6 je 486
  passed, 4 deselected (vor beiden Runden 411); py3.13 `ruff check src
  tests` sauber, `compileall src` ok auf allen drei, `pytest -m slow`
  4 passed. Nicht gefahren: Windows, GitHub-CI (laeuft nur fuer PRs gegen
  main; dieser PR ist auf den #75-Zweig gestapelt).

## [2026-11-19] Supersession #50/#52/#54: nicht ersetzte Teile auf main

Supersedes #50 (`21b51d1`), #52 (`c92d322`), #54 (`8c92301`). Frischer Zweig
von main `8530866` (nach #74); nur Inhalte, die #51/#74 nicht ersetzt haben.
Herkunft: #50/#54 aus Claude-Cloud-Sitzungen, #52 aus der Codex-Linie.
Vorregistrierungen "vor den Daten" belegt ueber die Original-Commits
`768fb19` (W4 v01), `82e2738` (O1-Entscheid + W4 v02), `994fdf9` (PHY051);
die PR-Zweige bleiben deshalb bestehen.

### Added (byte-identisch uebernommen)
- #50: PHY044-WL (blinde WL-Kalibrierung, Numba-Zwilling), PHY045 (O1-Test),
  PHY046 (W4 v02, Wolff pro Flaeche), PHY047 (Neuauswertung pro Flaeche),
  PHY048 (square-V&V, post hoc) mit Reports und Tests; Specs O1-Entscheid
  v01, W4-Prereg v01/v02 (Lineage), PR50-Selbstpruefung.
- #52: PHY049 (Correlation-Ratio-Engine), PHY050 (FSS-Recovery-Gate) +
  `results/260928 PHY050 deterministic G4 gate.json`; Specs W4 v03/v03a; die
  #52-Fassungen von Provenienz-Addendum und PHY046-Interpretationsnote.
- #54: PHY051 (triangular/kagome pro Flaeche) mit zwei Reports je Gitter,
  PHY051-Prereg, Cross-Family-Review PR50-52 (deren Merge-Plan "#51
  schliessen" ist durch den #51-Merge vom 2026-10-19 ueberholt).
- `numba>=0.67` in `requirements-dev.txt`; BLAS-Pin-Regel in `AGENTS.md`.

### Changed
- PHY042: additiver Legacy-Block fuer PHY044-WL (`PHY042_REPORT_V01`,
  `DOMAIN_THRESHOLD`, `_UNMEASURED_REASON`, `_walker_domain`,
  `_domain_status`; Wortlaut #50). `_walker_domain` laeuft ueber das
  main-`_validity_domain`: ein NaN-Spread beendet die Domaene (in #50 galt er
  als gueltig). `_pair_domain_limit` ist bewusst nicht uebernommen.
- test_phy044_wl: Band B gegen die #50-Prereg v01 statt gegen live
  `REF_BAND["nn_mc"]` (auf main entfernt); neuer Test, dass B nicht aus dem
  live-Ledger stammt.
- PHY051: die 7 offenen Codex-Befunde von #54 eingebaut (Eingabe gegen
  `PHY051_PLAN`, O1-Label nur bei `overall_pass is True`, Jackknife-SE
  fail-closed, BLAS erzwungen, Vollvergleich des regenerierten Reports,
  SOURCES-Korrekturzeile zum nicht gemessenen triangular-Lauf-Intervall).
  Beide committeten PHY051-Reports regenerieren unveraendert (Vollvergleich).
- README: Abschnitt Supersession (Alias-Tabelle PHY044-WL/-W4, geltende
  W4-Prereg, W4 v02 als FINDING unter eigener Prereg, O1 formal offen mit
  Grenzen, W4 v03 ohne Produktionsdaten, PHY051). spec/260703: nur neuer
  Nachtrag zur Normierungs-Provenienz.

### Not taken (Grund)
- Alle #50/#52-Aenderungen an PHY041/042/043, deren Tests und an
  spec/260808: durch #51/#74 strenger ersetzt.
- `results/260926 PHY043 report erratum.md`: wiederholt den von #51
  widerlegten Power-Satz.
- `results/260926 PHY042 domain semantics erratum.json`: traegt die
  schwaechere #50-Semantik ("partial" quotierbar); main fuehrt das Erratum
  als Prosa.
- core-v2-Docstring ("per Site falsifiziert") und README-Aussage "O1
  entschieden": O1 bleibt bis zum Cross-Family-Review offen.
- ci.yml-Aenderung aus #52/#54 (`pull_request` ohne Branch-Filter,
  PHY050-G4-Schritt): main-CI bleibt Pruefmassstab.

### Tests
- Diskriminierung (`Tools/diskriminierung.py`, alle `provenienz_klasse`
  VOLL): Legacy-Domaene 3/3 (DK-20261119T151713-29b9ea6084e8), Band B 3/3
  (DK-20261119T151944-74022f253a2a), PHY051-Codex-Befunde 5/5
  (DK-20261119T152937-eb3e08b1418f). Testzahlen nur gemessen im PR-Text.

## [2026-11-17] W4-Folgearbeit: Regressionsschutz Claim-Pfad, NaN-feste Domaenengrenzen (#63)

Folge-Issue zum Review von #51 (`f679442`). Kein Messlauf, keine neue Zahl:
gepinnte Evidenz in `results/` ist byte-unveraendert. Die Aenderungen an
PHY042 sind verhaltensgleich fuer endliche Eingaben (reine Extraktion).

### Fixed
- **K-1 — PHY042 Domaenengrenzen:** `max(dom_a[0], dom_b[0])` behielt oder
  verlor ein NaN je nach Argumentreihenfolge
  (`_pair_inside_domains(0.6, A, (nan, .67))` -> True, vertauscht -> False).
  Ein Helfer `_common_domain` bildet den Schnitt jetzt fuer alle drei
  Paar-Gates; fehlende Domaene, nicht-endliche Grenze und leerer Schnitt
  heissen einheitlich "keine gemeinsame Domaene" (fail-closed, im Lauf heute
  nicht erreichbar).
- **K-2 — PHY043 `_is_pilot_budget`:** `int()` schnitt ab
  (`n_measure=400.9` zaehlte als Pilot). Zaehler muessen echte Ganzzahlen
  sein (builtin oder numpy, kein bool/float).

### Changed
- **F-1 — PHY042:** die globale Leck-/Restmassen-Aggregation ist aus
  `run_phy042` in die reinen Funktionen `_global_leak_max` und
  `_global_uncovered_max` gezogen.
- **F-4 — PHY042:** die Paar-Tabelle (`quotable` aus dem Verdikt) liegt in
  `_assess_pairs`; `run_phy042` liest sie nur noch.
- **K-3 — PHY042:** der aufruferlose `_pair_quotable` ist entfernt.

### Tests
- F-1 NaN/inf an erster, mittlerer und letzter Iterationsposition; F-2/F-3
  `COVERAGE_UNCOVERED` und `COVERAGE_LEAK` durch `_assess_pair` mit den
  Produktions-Metriken auf echten `WLResult`-Objekten (keine Stubs); F-4
  Paar-Tabelle; F-5 Docstring "Paar-Helfer Ende-zu-Ende" statt "als Ganzes";
  K-1 beide Argumentreihenfolgen; K-2 Float-/NaN-/String-Zaehler.
- Diskriminierung gemessen (2026-11-17, py3.13): 13 Mutanten (Guard
  zurueckgenommen) -> 13 rot, jeweils per Assertion, kein Absturz.
- `pytest -m "not slow"`: 241 passed, 4 deselected (vorher 235; verified 2026-11-17, py3.13).

## [2026-09-27] W4 Evidence-Contract Hardening (#45)

### Fixed
- **PHY042 Ein-Walker-Semantik:** Ein einzelner WL-Walker erzeugt keine
  scheinbar gemessene Spread=0-/Voll-Domaene mehr. `walker_spread` und
  `domain_tmax_spread004` sind dann `null`; alternative PHY032-Evidenz
  bleibt separat als `effective_domain_basis` ausgewiesen.
- **Pair-Gate fail-closed:** Paar-Crossings sind nur mit zwei explizit
  belegten Domaenen quotierbar.
- **PHY043 Report-Metadaten:** Seedzahl und maximales L werden aus dem
  Lauf-Report gelesen; der veraltete Hardcode `n_seeds=4, L<=19` ist weg.
- **PHY041 1/t-Instrumentierung:** echte B&P-Aktivierung und Umschalt-Sweep
  werden jetzt im `WLResult` persistiert; zuvor blieben die geerbten
  Defaultwerte `False/0` trotz aktiver 1/t-Politur stehen.
- **PR-Review-Haertung:** PHY032-Fallback-Domaenen pruefen jetzt beide
  Temperaturgrenzen; das W4-Produktionsminimum kann nicht unter 3 Walker
  abgesenkt werden; PHY043 generalisiert die 1-%-Power-Aussage nicht mehr
  auf beliebige n_seeds/L-Budgets.

### Changed
- Honeycomb-Literaturledger auf aktuelle Quellenfassungen rebaselined:
  Jiang/PTEP 0.572(3) und 0.576(4); arXiv:2406.12076v4 Y2
  0.575(8)/0.576(3), Y4 0.551(11)/0.568(1); Okabe/Otsuka 0.573 bleibt als
  rough estimate. Alte arXiv-v1/beta-Konversionen sind explizit
  `superseded`, nicht geloescht.
- W4 ist in `spec/260927 PHI HEX w4 preregistration v01.md`
  vorregistriert: >=3 Walker je produktivem L, L64-Kalibrierung vor
  L96/128, explizite Modellwahl-Systematik und INCONCLUSIVE-Stopregeln.
- **PHY044** als ausfuehrbarer Kalibrierungsrunner: L=64/2-Walker-WL/1-t
  plus Wolff-Quercheck auf identischen T-Punkten; misst Kosten, Coverage,
  1/t-Aktivierung und Y2-Disagreement, ohne einen T_BKT-Claim zu erzeugen.

## [2026-08-08] PHY043 O1-Quercheck + Review-Nachtrag + Lint-Baseline-Pin

Vertragsquellen: `spec/260808 PHI HEX phy043 triangular convention-free
crossing method v01.md` + `spec/260710 PHI HEX code audit v01.md` §4.

### Added (PHY043 — Audit-Punkt O1, Finding, kein Bestwert)
- **Konventionsfreier Quercheck triangular:** Binder U4 und
  Korrelations-Ratio xi_2/L (Strukturfaktor, drei Minimalmoden des
  Rhombus-Torus) auf L=9/13/19/25, T=1.36..1.70, 8 Seeds, 800 Messungen,
  seed=42; Stream-Basis 900 MIT T-Index (Audit O2 umgesetzt, kein CRN).
  Gate-Log: `results/260808 PHY043 triangular convention-free crossing
  report.txt` (OVERALL PASS 6/6, ~688 s).
- **Befund:** alle xi_2/L-Splay-Temperaturen 1.50..1.60, U4 1.60..1.64 —
  oberhalb 1.41, Merge-Region intakt, KEIN Splay unter 1.40. Qualitativ
  konsistent mit der Referenz-Lage 1.418; KEINE Stuetzung fuer ein wahres
  T_BKT beim per-Site-Wert 1.4007 oder darunter.
- **Grenze PHY043 (frueher als NR-PHY043-01 gefuehrt, Label 2026-10-17 entfernt):** 1%-Diskriminierung bei diesem Budget UNBEWERTET
  (keine Power-Analyse; Splay-Lagen sind logarithmisch driftende obere
  Schranken; Korrektur 2026-10-17 nach PR #51 Codex). O1 bleibt
  formal offen (naechster Pfad: Konventions-Nachweis je Referenz in
  SOURCES.md); kein per-Site-Code-Fix bis dahin.
- Methodische Leitplanken: adjacent-Crossings nach M1/P2-Vertrag,
  persistente 2-sigma-Splays (min. 2-Punkte-Tail), parametrischer
  Bootstrap; universeller (xi_2/L)*-Anker bewusst NICHT verwendet
  (gilt fuer tau=i, nicht fuer den Rhombus-Torus tau=exp(i pi/3)).
  Pilot mit PHY030-Budget dokumentiert (nicht diskriminierend ->
  Power-Korrektur VOR dem Evidenz-Pin, Spec §4).
- Test-Gates: exakte Orakel (iid-U4 = 2 - 1/N, Spin-Wellen-
  Modenbuchhaltung, Geometrie-Summe), fails-closed-Vertraege der Finder,
  Mini-MC-Smoke (`tests/test_phy043_convention_crossing.py`).

### Fixed (Review-Nachtrag 2026-08-08, zwei unabhaengige Passes)
- **N1 (P2, M3-Klasse) — PHY040:** BILANZ-Print crashte ohne
  Paar-Crossing ({None:.4f} TypeError) VOR dem JSON-Report — None-Guard
  wie in PHY041; Output im Valid-Pfad byte-identisch, Sampler
  unveraendert.
- **N2 (Lineage) — PHY029:** Docstring claimte den per Audit H1
  zurueckgezogenen V&V-Anker "+0.16%" — nachgezogen.
- **Lint-Baseline-Drift (Infra):** ruff 0.16.x erweiterte die
  Default-Regelauswahl; das CI-Gate (installiert neuestes ruff) waere
  ohne Code-Aenderung von 0 auf 119 Findings gesprungen (verifiziert mit
  0.16.2). Regelauswahl in `ruff.toml` explizit gepinnt (E4/E7/E9/F).

### Documented (offen, bewusst nicht still gefixt)
- **O8:** PHY040-WL-Kernel teilt Stream (seed,1) ueber alle L
  (O2/O3-Klasse, war nirgends inventarisiert; Bit-Repro-schonend nur
  kommentiert).
- **O9 (O7-Erweiterung):** DefectTracker-L_min in Roh-Schritten,
  vacuous Torus-Ladungs-Gate, helicity_terms-Fallback 3x zu gross
  (toter Pfad), required_sample_size-Stream-Kollision bei
  n_trials > 1000.
- Messpipeline erneut defektfrei verifiziert (edge_disp min-image 0/alle,
  Wolff vs exakte Transfer-Matrix 0.4 sigma und vs unabhaengige
  Metropolis-Referenz 0.56 sigma, F2/F4 vs exakte Quadratur 1e-11/1e-7).

## [2026-07-14] Python-Floor 3.12 + numpy 2.5.1 (fleet-weiter py3.10/3.11-Drop)

### Changed (Infra)
- **CI-Matrix** `["3.10","3.11","3.12","3.13"]` -> `["3.12","3.13","3.14"]`; Lint-Job
  py3.11 -> py3.12; `ruff.toml` `target-version` py310 -> py312.
- **numpy-Floor** `>=1.26` -> `>=2.5.1` (numpy 2.5.x traegt Requires-Python >=3.12,
  keine cp310/cp311-Wheels). Loest den geschlossenen Dependabot-Bump #28.
- Grund: Marco-Entscheid 2026-07-14, py3.10/3.11 fleet-weit droppen.

## [2026-07-10] Code-Audit: P0-Geometrie-Fix square + Pol-Guards + Gate-/Test-/Infra-Haertung

Drei unabhaengige Review-Passes ueber den ganzen Stack; jeder Befund vor dem
Fix verifiziert. Vertragsquelle: `spec/260710 PHI HEX code audit v01.md`.

### Fixed (Physik-relevant)
- **P0/H1 — PHY028 `build_square_lattice`:** (min,max)-Kantensortierung
  invertierte fuer die 2L Wrap-Bonds das Vorzeichen von `edge_disp`;
  `sin_accum` war systematisch falsch (Upsilon ~25% zu tief; L=16/T=0.90:
  0.486 statt 0.646). Betroffen per Import auch PHY039 + PHY040. Alle drei
  deterministisch (seed=42) neu gerechnet:
  - PHY028: Paare (8,16)=0.8867 (-0.76%), (16,32)=0.8841 (-1.05%) — das
    fruehere "+0.16%" war ein Zufallstreffer des Bug-Codes; 1%-Gate jetzt
    ehrlich knapp FAIL, V&V-Anker auf "~1% bei L<=32" herabgestuft (Gate
    NICHT aufgeweicht). Alter Report mit SUPERSEDED-Header als Lineage.
  - PHY039: Y4-Dip liegt auf den korrigierten Kurven AUSSERHALB des
    T-Fensters [0.85,0.95] (alle L am Gitterrand) — Dip-Gates ehrlich FAIL;
    die fruehere Dip-Lage 0.9316 ist als Bug-Artefakt zurueckgezogen.
  - PHY040: WL-Kurven/Paar-Werte auf korrigierter Geometrie neu — Paare
    jetzt (12,16)=0.9005 (+0.85%), (12,24)=0.9117 (+2.10%), (16,24) ohne
    Crossing; Bias-Gate ehrlich FAIL (OVERALL FAIL = Pipeline-Integritaet
    PASS + ehrlicher finite-size-Befund). Zusaetzlich Ehrlichkeits-
    Korrektur: die 1/t-Phase (B&P) war mit den committeten Parametern
    TOTER CODE (Umschaltbedingung nie wahr; Re-Run-Instrumentierung
    bestaetigt "1/t-Phase=NIE" live) — Method-String korrigiert,
    `one_over_t_engaged`-Instrumentierung; Sampler unveraendert (echte
    B&P-Phase bleibt PHY041).
  Kern-Torus (0/243 Bonds), honeycomb-/kagome-Builder: verifiziert NICHT
  betroffen. Gate: `tests/test_phy028_square_geometry.py` (Uniform-Twist-
  Orakel + min-image-Konsistenz).
- **P1/M1 — Pol-Artefakt in allen C-freien Paar-Root-Findern** (PHY028/029/
  030v01/030v02/031/040; via Import PHY032-035/041/042): der Pol von 1/R am
  finite-L-NK-Crossing wurde als Nulldurchgang interpoliert (verifiziert:
  Szenario ohne WM-Wurzel lieferte T_BKT=1.449). Jetzt R>0-Guard
  (physikalischer WM-Ast); Pol-Rejektions-Orakel als CI-Gates.
- **P1/H2 — PHY041 Coverage-Luecke:** kanonische Masse auf produktions-
  unbesetzten Bins war ungegatet (maskierte Renormierung haette still
  verfaelscht) — `uncovered_canonical_mass` + Gate (Backport PHY042).

### Fixed (Robustheit/Gates)
- PHY034-038: None-Paar-Schaetzer crashten VOR dem Gate-Report (TypeError
  statt FAIL-Evidenz) — None-sichere Reports, FAIL-Pfad schreibt Evidenz.
- PHY041/042: PHY032-Drift-Guard und Wolff-Y2-Gate konnten vacuous passen
  (leerer Parse / leere Validitaets-Domaene) — Parse-Vertrag + Domaenen-
  Praesenz-Pflicht. PHY042: n_walkers=1-Crash gefixt; Paar-Print nutzt
  PHY041_PAIRS-Konstante. PHY040/041: Anneal-/WL-Schleifen-Caps (lautes
  Scheitern statt Endlos-Haengen).
- PHY026: vacuous `PASS_CLUSTER_NONTRIVIAL` -> 0.05<frac<0.95; PHY028/031:
  fails-open-Paar-Gates -> fails-closed + an groesstes Paar gebunden;
  PHY030v02: Residuen konsistent bei T_min + `C_at_bound`-Diagnose.
- RNG-Dokumentation: 300+-Stream-Kollision PHY028/PHY039 inventarisiert
  (Code-Kommentare; Streams unveraendert = Bit-Repro der Reports erhalten).

### Added (Tests: 113 -> 139 fast)
- `tests/test_phy028_square_geometry.py` (H1-+M1-Regressions-Orakel),
  `tests/test_module_smoke_gates.py` (phy017/PHY027/PHY029/phy024 R0+R2 —
  vorher NULL Coverage), Coverage-Massen- + Parse-Vertrags-Gates fuer
  PHY041. Tests 139/139 fast + 4/4 slow PASS (verified 2026-07-10).
- 6 Sub-4s-Tests von `slow` in die CI-Suite geholt (u.a. der RNG-Stream-
  Bit-Vertrag PHY031/032 — lief vorher NIE in CI).
- Zahnlose Tests geschaerft: Referenzkonventions-Gate prueft jetzt
  Produktions-Konstanten (REF_BAND/REF_MULTI/REF_DEDIC); Edge-Rejektions-
  Gate erzwingt None bei Rand-argmin; REF_BAND-Token-Check exakt.

### Changed (Provenance/Infra)
- `tests/test_sources_integrity.py` gehaertet: pfadgebundenes Matching
  (Ziel-Spalte), CRLF-Varianten NUR fuer Windows-Staging-Zeilen,
  Scope-Escape-Gate fuer .py, `docs/` im Scope. Aufgedeckte Altlasten
  (4 repo-native results-Zeilen mit CRLF-Staging-Hashes; phy024-R0-Zeile
  mit Ziel `src` statt `src/phy024`) per Korrektur-Zeilen gepinnt
  (append-only).
- CI: ruff lintet jetzt auch `tests/`; Python-Matrix + 3.13. Dependabot:
  pip-Ecosystem ergaenzt (requirements-dev.txt war unueberwacht).
- ADR-001: datierter Nachtrag (dde-Doppelhaltung entfaellt laut AGENTS.md;
  "CI = Syntax-Gate" ueberholt). README: Mess-Stand square re-baselined,
  PHY042-Repro-Kommando, Naechste-Stufe-Punkte 4-6 (Audit O1/O4).

### Offen (bewusst NICHT still gefixt — Audit §2)
- O1: Konventionsfrage per-Site-Upsilon vs NK-Gerade auf nicht-quadratischen
  Gittern (triangular-Faktor 0.866) — Quercheck vor jedem neuen Claim.
- O2: T-Scans teilen RNG-Stream je (L,Seed) (Common-Random-Numbers,
  dokumentiert); O3: 300+-Basis doppelt gebucht; O4: Re-Runs PHY030v02/
  032/033 mit Pol-Guard; O5: PHY025-Generator nur in Drive-Lineage;
  O6: PHY034-CI approximativ (im Report ausgewiesen).

## [2026-07-07] Provenance-Reparatur: SOURCES.md-Integritaets-Audit + CI-Gate (Issue #21)

Reine Provenance-Reparatur, keine Ergebnis-Aenderung: der PHY042-Befund
bleibt unveraendert (quotable nur Paar (24,32); NR-PHY042-02/03 bestehen;
kein finaler T_BKT-Claim).

### Added
- SOURCES.md-Abschnitt "Integritaets-Audit 2026-07-07" (append-only
  Nachtrag): pinnt den PHY042-Gate-Report
  `results/260707 PHY042 honeycomb wl-fss L24-32-48 gate report.json` mit
  voller SHA-256 `19a9ce3c…eefa3cf` (committete Bytes des Merge-Commits
  `856d35e`, Git-Blob `41aeb90e` als Zusatz-Locator) — schliesst Issue #21.
- 24 weitere Audit-Zeilen: Voll-Audit fand 25 committete Dateien ohne
  byte-genau passende SOURCES-Zeile — 11 durch spaetere PR-Modifikation
  nach korrektem Erst-Eintrag (Klasse `stand`), 14 ohne jemals passenden
  Byte-Match bzw. ohne Eintrag (Klasse `korrektur`; Erst-Hashes stammten
  von Staging-Staenden vor Review-Fixes). Alt-Zeilen bleiben als Lineage
  unveraendert stehen.
- `tests/test_sources_integrity.py` (schnelles CI-Gate, MC-frei): (1) jede
  committete Datei unter `src/ tests/ spec/ results/ archive/` braucht eine
  byte-genau passende SOURCES-Zeile (CRLF/LF/BOM-Varianten fuer
  Windows-Staging-Alt-Eintraege erlaubt); (2) PHY042-Report zusaetzlich
  ueber volle SHA-256 gepinnt. Tests 113/113 PASS (verified 2026-07-07).

## [2026-07-06] PHY042 — Honeycomb WL-FSS L=24/32/48 (Voll-Lauf, getrennte Y2/Y4-Kanaele, Multi-Walker-Systematik)

Setzt die in PHY041/PR #18 vertraglich benannte "Naechste Stufe" um: L=32/48
mit demselben gitter-agnostischen WL/1-t-Kernel, getrennte Upsilon_2-/
Upsilon_4-FSS und mehrere g(E)-Walker als Sampler-Systematik. **Ergebnis ist
ein FINDING, kein neuer T_BKT-Bestwert und kein finaler T_BKT-Claim.**

### Added
- `src/260706 PHY042 honeycomb wl fss v01.py` + `spec/260706 PHI HEX phy042
  honeycomb wl fss method v01.md` + `tests/test_phy042_wl_fss.py` (6 schnelle
  MC-freie Gates, PASS verified 2026-07-06, + 1 slow Job-Smoke). Kernel/Analyse
  1:1 aus PHY041/PHY040 (single source of truth); Delta: skalierte Produktion
  `max(30000, 60*nbins)`, 3 unabhaengige Walker bei L=32/48 (kollisionsfreier
  Stream-Vertrag), deterministisch je (seed, stream).
- Gate-Log `results/260707 PHY042 honeycomb wl-fss L24-32-48 gate report.json`
  (`overall_pass=True`, 9/9 Pipeline-Gates, Lauf 2026-07-06, ~3498 s wall,
  `master_seed=42`, `lnf_final=1e-5`). Die Gates pruefen Pipeline-**Integritaet**,
  nicht Physik-Wahrheit.

### Mess-Ergebnis (ehrlich, Finding)
- Gate A: aligned `Upsilon_2(0) = 3/4 J` exakt PASS; Rand-Leak max 1.6e-10;
  unbesetzte kanonische Masse in-Domaene max 1.9e-10.
- Validitaets-Domaene `T_max` (Walker-Spread < 0.04): L24=0.67, L32=0.60,
  L48=0.585.
- Upsilon_2-Paar-Schaetzer (C-eliminiert, Mittel-Kurven, nur relativ zum
  Referenzband): (24,32)=**0.5875** (belastbar), (24,48)=**0.5898**,
  (32,48)=**0.5916**.
- **NR-PHY042-02:** Nur das Paar (24,32) crosst in beiden Validitaets-Domaenen
  (quotable). (24,48) und (32,48) crossen ausserhalb der Domaene und sind bei
  diesem Statistik-Budget NICHT belastbar (Walker-Spread 0.033 bzw. 0.039 in
  T_BKT vs. 0.013 fuer (24,32)).
- **NR-PHY042-03:** Der Upsilon_4-Dip ist bei L in {32,48} nicht walker-robust
  (L=24 robust bei T=0.65; L=32/48 walker-abhaengig). Upsilon_4-FSS oberhalb
  L=24 braucht mehr Produktion.
- **Grenzen:** L=48 bleibt endlich; die Walker-Systematik misst nur den Sampler
  (g(E)-Bias), nicht den finite-size-Bias. Kein T_BKT-Bestwert-Claim ohne
  Cross-Family-Review.

### Docs
- README: PHY042-Abschnitt (Finding, Gate-/Diagnostik-Tabelle, Paar-Tabelle,
  NR-02/03) + Review-Stand-Zeile auf PHY042/PR #20 + "Naechste Stufe" auf die
  offenen Produktions-Punkte aktualisiert. Referenz-Einordnung bleibt
  ausschliesslich ueber das Honeycomb-Referenzband (Doc-Drift-Gate bindend).

## [2026-07-02] PHY041 — WL-entropischer Helicity-Modul auf HONEYCOMB (18x-Kernel, echte B&P-1/t-Phase, Auto-Fenster, Leak-Gate)

Setzt den in der PHY040-Methoden-Spec (§6) vertraglich benannten
honeycomb-Follow-up um — mit drei web-recherchierten Haertungen und einem
dabei gefundenen realen Konvergenz-Befund im PHY040-Phasenschema.

### Added
- `src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py` +
  `tests/test_phy041_honeycomb_wl.py` (+7 schnelle MC-freie Gates, +1 slow) +
  Gate-Log `results/260702 PHY041 … report.txt` (OVERALL=PASS, ~200s lokal).
  - **Gitter-agnostischer Kernel:** WL-/Produktions-Walk auf (Adjazenz,
    Kanten, Bond-Projektionen) statt square-Hardcode; skalar-optimiert
    (Block-RNG je Sweep + math.cos statt numpy auf 3-Element-Slices):
    **~18x schneller** (L=12/16/24 komplett in ~3.5 min; PHY040 square
    brauchte ~45 min). Analyse-Mathematik (Rueckgewichtung, Υ₂/Υ₄,
    C-eliminierte Paare) 1:1 aus PHY040 importiert (single source of truth).
    Gates: lokale ΔE == volle Energie-Differenz; Aggregat-Orakel
    Υ₂(0) = 3/4 J exakt (beide Richtungen, groessen-unabhaengig).
  - **Echte 1/t-Phase (Belardinelli & Pereyra):** Halbierungen per
    B&P-Kriterium „alle Bins besucht" (H_min ≥ 1) statt strikter Flachheit;
    1/t-Wechsel am Halbierungs-Ereignis. **Selbst-Debug-Befund:** im
    PHY040-Phasenschema waren die strikten Flachheits-Epochen so langsam,
    dass lnf(t) nie 1/t erreichte — die 1/t-Politur griff NIE, der
    Standard-WL-Saettigungsfehler blieb (auf honeycomb L=12 als
    Walker-abhaengiger g(E)-Bias messbar: ~0.02 in ⟨E⟩/N, bis 0.06 in
    Υ₂(0.65)). Mit echter Politur (lnf_final=1e-5): ⟨E⟩/N-Abweichung <0.009.
    (PHY040s square-Resultate bleiben gueltig — dort gegen Wolff validiert;
    der Befund erklaert aber dessen Walker-Sensitivitaet und ist fuer alle
    Folge-Laeufe behoben.)
  - **Auto-Energiefenster aus Wolff-Ankern** (T_lo=0.50/T_hi=0.70, Mittel ±
    k·std, Minimal-Margen, Grundzustands-Floor-Guard −1.5+0.03 gegen
    unreachable Bins) statt hartkodiertem Fenster; **hartes Leak-Gate**
    (kanonisches Gewicht in den aeussersten 3 Bins je Rand < 1e-3 fuer
    JEDES Analyse-T; gemessen max 1.6e-10) statt Kommentar + manuellem
    T-Gitter-Trim.
  - **Zweifache arXiv-unabhaengige Quervalidierung:** (a) frisches Wolff
    (L=12, beide Twist-Richtungen): ΔE ≤ 0.009, ΔΥ₂ ≤ 0.010;
    (b) deterministischer **Drift-Guard gegen die committed PHY032-Evidenz**
    (Υ(T,L)-Messgitter L=12/24, zur Laufzeit geparst, Muster PHY037): alle
    16 Punkte innerhalb max(4·SEM, 0.025), max. Ausschoepfung 46%.
- `spec/260702 PHI HEX phy041 honeycomb entropic tbkt method v01.md`:
  Methoden-Spec (Vertrags-Quelle) — Delta zu PHY040, Validierungs-Vertrag,
  ehrliche Bilanz, naechste Stufe (L=32/48 + 2./4.-Ordnungs-FSS).

### Mess-Ergebnis (ehrlich, NICHT getunt)
- C-eliminierte WM-Paare auf den GLATTEN WL-Kurven: (12,16)=**0.5951**
  (+3.86% vs 0.573), (12,24)=**0.6029** (+5.22%), (16,24)=**0.6087** (+6.22%).
- **Konsistenz-Anker:** WL(12,24)=0.6029 reproduziert den Wolff-Paar-Stand
  PHY032 (12,24)=0.6014 auf ~0.0015 — gleicher Estimator, gleiches L,
  unabhaengiger Sampler. Der +4-6%-Offset bei L≤24 ist damit nochmals als
  finite-size (nicht Sampler-Rauschen, nicht Statistik) bestaetigt — deckt
  sich mit der gesamten PHY034-038-Bilanz und PHY040.
- Υ₄-Dip erstmals auf honeycomb **rauschfrei** lokalisiert (L=24: T=0.65,
  finite-size nach oben verschoben wie PHY039/square; L=12/16 am
  T-Gitterrand — ehrlich ausgewiesen).
- Fuer T_BKT-Praezision ist das bewusst KEIN neuer Bestwert (L≤24 <
  PHY032-L=48); der Wert der Stufe ist der validierte, 18x schnellere,
  gitter-agnostische entropische Apparat + die B&P-Korrektur. Naechste
  Stufe (Spec §6): L=32/48 + FSS wie arXiv:2406.12076.

### Docs
- README: Testzaehler-Drift behoben (Suite ist seit PR #15 nicht mehr 90,
  sondern **112 gesammelt** = 103 schnelle + 9 slow; CI fuehrt `-m "not slow"`
  aus → **103 passed, 9 deselected** [CI-verifiziert 2026-07-03], die 9 slow
  lokal mit-slow verifiziert), PHY041-Abschnitt + Repro-Zeile ergaenzt,
  Serie PHY024-040 → PHY024-041.

## [2026-06-19] Fixed — portable Engine-Imports (6 Module standalone lauffaehig)

### Fixed
- Sechs Module (`PHY026/027/028/029/039/040`) trugen historisch einen
  hartkodierten Sandbox-Dev-Pfad `sys.path.insert(0, "/home/claude")`. Ausserhalb
  der Sandbox brach damit das im README („Reproduzieren") dokumentierte
  Standalone-Ausfuehren `python "src/<modul>.py"` mit
  `ModuleNotFoundError: No module named 'phi_hex_core_v2'` (bzw.
  `phy026_wolff_cluster`). Reproduziert auf Windows/py3.14.
  - **Fix:** jedes Modul loest seine Engine-Abhaengigkeiten jetzt ueber den
    bereits in `PHY030 v02`/`PHY031-033` etablierten portablen `_load`-Helfer auf
    (`importlib.util.spec_from_file_location` relativ zu `Path(__file__)`,
    Registrierung in `sys.modules`; handhabt die Leerzeichen in den Engine-
    Dateinamen). Kein `sys.path`-Eingriff, kein Sandbox-Pfad mehr.
  - **Reine Struktur-Aenderung, keine Physik beruehrt:** alle 82 schnellen
    Korrektheits-Gates unveraendert PASS; Import-Phase aller 6 Module + Kern in
    natuerlicher Reihenfolge OHNE conftest aufgeloest (`ALL-IMPORTS-OK`);
    `ruff check src` + `compileall src` gruen; `PHY026` standalone OVERALL=PASS.
  - **Kein neuer Mess-Stand**, keine Quelldaten/SOURCES.md beruehrt.

## [2026-06-16] PHY040 — Wang-Landau-entropischer Helicity-Modul: trennt Statistik- vom finite-size-Limit

Liefert den in PHY039 als „fehlender Baustein" benannten ENTROPISCHEN Sampler
(Wang-Landau, wie die honeycomb-Referenz arXiv:2406.12076). Aus EINEM Lauf je L
folgen GLATTE, rauschfreie Upsilon_2(T)/Upsilon_4(T).

### Added
- `src/260616 PHY040 wang-landau entropic helicity v01.py` +
  `tests/test_phy040_wang_landau.py` (+5 schnelle MC-freie Gates, +1 slow) +
  Gate-Log `results/260616 PHY040 … report.txt` (OVERALL=PASS).
  - **Methode:** Wang-Landau-g(E) (Wang&Landau PRL 86,2050(2001)) mit
    1/t-Konvergenz (Belardinelli&Pereyra JCP 127,184105(2007)), Energie auf das
    BKT-Fenster beschraenkt; Produktionsphase sammelt MIKROKANONISCHE Helicity-
    Aggregate <A>_E (beide Richtungen); kanonische Rueckgewichtung ->
    Upsilon_2(T), Upsilon_4(T) fuer ALLE T aus EINEM Lauf.
  - **Korrektheit (arXiv-unabhaengig):** WL-<E>(T) und WL-Upsilon_2(T) decken
    sich mit direktem Wolff auf < 0.6 % (L=12, T in {0.80,0.893,1.00}).
  - **T_BKT (C-eliminierte Paare, square-Goldstandard 0.89290):** (12,16)=0.7923
    (−11.3 %), (12,24)=0.7925, (16,24)=0.8365 (−6.3 %) — der Paar-Schaetzer
    unterschaetzt bei L<=24, aber der Bias SCHRUMPFT MONOTON mit L.
  - **Schluessel-Befund:** das entropische Sampling entfernt das STATISTISCHE
    Rauschen (PHY039-Limit: Upsilon_4-Dip jetzt deterministisch glatt), NICHT
    den finite-size-BIAS (schrumpft mit L, braucht L>=32; vgl. PHY028 (16,32)
    <1 %). Die zwei Limits sind damit sauber GETRENNT — Statistik-Limit geloest,
    finite-size-Limit verbleibt (deckt sich mit PHY037/038).
  - **Naechste Stufe:** der gitter-agnostische API (Adjazenz + Bond-
    Projektionen) ist bereit fuer groessere L + den honeycomb-Follow-up.
- `spec/260616 PHI HEX wang-landau entropic helicity method v01.md`: Methoden-
  Spec (Vertrags-Quelle) — WL/1/t, Produktionsphase, Rueckgewichtung, Bilanz.

## [2026-06-16] PHY039 — 4.-Ordnungs-Helicity-Modul (Minnhagen-Kim): validierte Observable, aber unter Wolff noise-limited

Web-recherchierte Best-Practice-Antwort auf das honeycomb-Limit (PHY034-038):
die dedizierte Referenz arXiv:2406.12076 (T_BKT=0.576(3)) bestimmt T_BKT mit der
ZWEITEN UND VIERTEN Ordnung des Helicity-Modulus als Ordnungsparameter — die
einzige im Repo bisher ungenutzte Observable. PHY039 implementiert, validiert
und bilanziert sie ehrlich.

### Added
- `src/260616 PHY039 fourth-order helicity modulus v01.py` +
  `tests/test_phy039_fourth_order_modulus.py` (+5 schnelle Gates, +1 slow) +
  Gate-Log `results/260616 PHY039 … report.txt`.
  - **Estimator (arXiv-unabhaengig):** der 4.-Ordnungs-Modul Υ₄ = F⁽⁴⁾/N wird
    aus Erst-Prinzipien (Faà-di-Bruno-Kumulanten von F(Δ)) hergeleitet und
    durch ein numerisches ORAKEL (4. Ableitung der exakten freien Energie auf
    einer fixen Stichprobe) auf **Maschinengenauigkeit** (rel-Fehler ~1e-8)
    bestaetigt. Methode: Minnhagen & Kim, PRB 67, 172509 (2003), cond-mat/0304226.
  - **Selbst-Falsifikation am Goldstandard** (square, T_BKT=0.89290(5)): der
    negative N·Υ₄-Dip (Minnhagen-Kim-Signatur des Sprungs) EXISTIERT und
    vertieft sich mit L. ABER seine Lage konvergiert unter Wolff NICHT sauber:
    richtungsgemittelt (Haertung: x+y, ~1/sqrt(2) Varianz) sitzt der L=16-Dip
    bei 0.9316 (+4.34%, finite-size nach oben), L=8 UND L=24 am Gitterrand; die
    Lage ist mess-richtungs-sensitiv (Einzel-x gab 0.890) — rausch-/finite-size-
    dominiert, KEIN Praezisionsgewinn ggue. der 2.-Ordnungs-Paar-Methode.
  - **Korrekte naechste Stufe (Vertrag):** nicht „mehr L / mehr Seeds"
    (PHY036/038 falsifiziert), sondern ein ANDERER Sampler — **Wang-Landau /
    multikanonisch** (+ Simulated Annealing), wie 2406.12076. PHY039 liefert die
    validierte Observable; der entropische Sampler ist der fehlende Baustein.
- `spec/260616 PHI HEX fourth-order helicity modulus method v01.md`: Methoden-
  Spec (Vertrags-Quelle) — Herleitung, Orakel-Gate, ehrliche Bilanz, API.

## [2026-06-12] PHY038 — honeycomb Hochstatistik: es ist KEIN Statistik-Problem

Hochstatistik-Versuch der HKS-Aufloesung (L<=64, n_seeds=16, n_measure=240,
n_burn=120 vs PHY036 8/140/60; ~32 min) + Methoden-Spec.

### Added
- `src/260612 PHY038 honeycomb hks highstat v01.py` + `tests/test_phy038_*.py`
  (+2 Konfig-/Geometrie-Gates) + Gate-Log in `results/`.
  - **Befund (definitiv):** verdoppelte Statistik aendert das (32,64)-Paar NICHT
    (0.6181 vs 0.6178 bei 8 Seeds), CI nicht enger. Der hohe (32,64)-Wert ist
    also KEIN Rausch-Artefakt; die Paare bleiben nicht-monoton (0.597/0.594/
    0.618), Extrapolation 0.647 (+13%). => honeycomb-Nicht-Aufloesbarkeit ist
    ein METHODEN-/finite-size-Limit, KEIN Statistik-Problem. Mehr Seeds/Sweeps
    loesen es nicht; noetig waeren L>=96..192 UND feineres T-Gitter (HPC).
- `spec/260612 PHI HEX hks tbkt extrapolation method v01.md`: Methoden-Spec
  (Vertrags-Quelle) fuer den wiederverwendbaren gitter-agnostischen HKS-Apparat
  + ehrliche Bilanz der ganzen PHY034-038-Serie.

### Fixed (Compliance)
- `SOURCES.md` (append-only) um die in PHY034-037 + PR#6 ausgelassenen
  repo-native Eintraege ergaenzt (src/tests/results je Experiment, echtes
  SHA-256-16) - SHA-First-/Lineage-Regel (AGENTS.md) nachgezogen.

## [2026-06-11] PHY037 — HKS-Extrapolation gitter-uebergreifend (ehrliche Methoden-Bilanz)

Generalisiert den HKS-Apparat (arXiv:1302.2900) auf honeycomb/kagome/triangular
und zieht die ehrliche Bilanz, WO die C-eliminierte Paar-Extrapolation aus kleinen
L sauber konvergiert - und wo nicht.

### Added
- `src/260611 PHY037 hks multilattice extrapolation v01.py`: parst die
  committed "T_BKT(L=a,b)"-Paar-Zeilen der PHY030/032/033-Reports ZUR LAUFZEIT
  (single source of truth, kein eingebettetes Daten-Duplikat) und extrapoliert
  je Gitter u=1/(ln Lc)^2 -> L->inf.
  - **Befund (ehrlich, nicht getunt):** kagome 0.8236 (−0.17% vs 0.825) SAUBER;
    honeycomb 0.5747 (−0.23% vs 0.576) SAUBER, aber NUR mit L=48 (ohne L=48
    kippt es, s. PHY035); triangular 1.4591 (+2.90% vs 1.418) UEBERSCHIESST -
    hier ist das BLANKE groesste Paar (1.3888) naeher an der Referenz. =>
    Klein-L-Paar-Extrapolation ist gitter-abhaengig + empfindlich auf das
    groesste enthaltene L, KEIN universelles Wundermittel (deckt sich mit HKS:
    L=48..192 noetig).
- `tests/test_phy037_hks_multilattice.py` (+5 Gates): Drift-Guard (geparste
  Paare == committed Reports), Extrapolations-Regression (Werte gepinnt),
  Methoden-Verdikt (honeycomb/kagome SAUBER, triangular UEBERSCHIESST), Wiring.
- `results/260611 PHY037 hks multilattice extrapolation report.txt`: Gate-Log.

### Added (Mess-Apparat)
- `src/260611 PHY036 honeycomb hks large ladder v01.py`: groessere Leiter
  L=16/24/32/48/64 (drei verschachtelte Paare bis (32,64); dank Vektorisierung
  L=64/N=8192 in ~11 min lokal), reine Wiederverwendung der parametrisierten
  PHY035-Bausteine. `tests/test_phy036_*.py` (+2 Konfig-/Geometrie-Gates).
  - **Befund (NEGATIV, entscheidend):** groesseres L STABILISIERT NICHT - es
    verschlechtert. Das (32,64)-Paar springt auf 0.6178 (CI[0.598,0.635];
    L=64 ist bei 8 Seeds rausch-dominiert), die Extrapolation ergibt 0.639
    (+11.5%). Der Limes WANDERT mit dem L-Set: 0.574 (L<=48) -> 0.605 (L<=32)
    -> 0.639 (L<=64). Cross-Check: (24,48)=0.5917 bit-identisch zu PHY032.
  - **Korrekte Schlussfolgerung der ganzen PHY034-037-Serie:** honeycomb-T_BKT
    ist aus lokal vertretbarer MC NICHT robust extrapolierbar; ehrlichster
    Stand bleibt der Roh-Paar-Wert ~0.59 (L≈48, +3% ueber Literatur, innerhalb
    finite-size). Belastbar braucht L>=48..192 MIT hoher Seed-Statistik.
  - `results/260611 PHY036 honeycomb hks large ladder report.txt`: Gate-Log.
- PHY035-Bausteine (`measure_cube`/`pair_estimates`/`make_hks_extrap_estimator`)
  um Keyword-Parameter `ladder`/`pairs`/`t_grid` erweitert (rueckwaerts-
  kompatibel; Defaults unveraendert) -> PHY036 reuse ohne Duplikat.

## [2026-06-11] PHY035 — honeycomb dichte L-Leiter: falsifiziert die PHY034-Lesart (Negativ-Result)

Praezisions-Follow-up zu PHY034 - und ehrliche Selbst-Falsifikation. PHY034
extrapolierte mit NUR 2 Paaren (2-Punkt). PHY035 misst frisch auf der dichten
Leiter L=8/12/16/24/32 (drei verschachtelte Verdopplungspaare; dank Kern-
Vektorisierung ~3 min lokal) und macht damit eine ECHTE >=3-Punkt-Extrapolation.

### Added
- `src/260611 PHY035 honeycomb hks dense ladder v01.py`: Wolff-Messung
  (phy032-Pipeline 1:1) + C-eliminierte Paare + OLS-Extrapolation (phy034-
  Primitive) + EIGENES Seed-Bootstrap-CI des Extrapolations-Werts.
  - **Befund (NEGATIV):** die drei Paare (8,16)/(12,24)/(16,32) liegen FLACH
    bei ~0.597-0.601 - keine saubere Drift gegen 0.573. Die >=3-Punkt-
    Extrapolation ergibt ~0.605 (CI[0.577,0.616]), OBERHALB der Referenzen.
    => PHY034 (0.574) war NICHT robust: das Ergebnis hing allein am Paar
    (24,48) (groesstes L, hier nicht in der Leiter). Bei L<=32 zeigt honeycomb
    KEINE belastbare Konvergenz; das deckt sich mit HKS (L=48..192 noetig).
  - **Cross-Check:** L=12/24 teilen den RNG-Vertrag mit PHY032 -> T(12,24)=
    0.6014 bit-identisch reproduziert (Mess-Pipeline-Integritaet).
  - OVERALL=PASS bedeutet hier ANALYSE-INTEGRITAET (Gate A exakt, 3 Paare
    endlich, PHY032-Repro, CI berechnet) - die Physik-Hypothese "clean
    convergence" ist bewusst KEIN Build-Breaker und als FAIL-Finding ehrlich
    dokumentiert (AGENTS.md: Negativ-Results sind Buerger erster Klasse).
- `tests/test_phy035_hks_dense_ladder.py` (+4 Gates, davon 1 slow): Geometrie-
  Orakel (Υ(0)=0.75 exakt), Extrapolations-Wiring (synthetische WM-Daten ->
  t_true exakt), Paar-Wiring, Mini-Wolff-Smoke.
- `results/260611 PHY035 honeycomb hks dense ladder report.txt`: Gate-Log mit
  vollem Υ(T,L)-Gitter + ehrlichem Negativ-Befund.

### Changed
- README/CHANGELOG: PHY034-Befund von "belegt/konsistent" auf "suggestiv, nur
  2-Punkt, durch PHY035 als nicht robust widerlegt" getempert (Lineage-
  Ehrlichkeit; PHY034 selbst war bereits als Konsistenz-Check caveated).

## [2026-06-11] PHY034 — honeycomb T_BKT: HKS-L->inf-Extrapolation (Methoden-Haertung)

Schliesst die in PHY032 als "erwartbar finite-size, NICHT methodisch" NUR
BEHAUPTETE Luecke und testet sie. Web-recherchiert + gegen-recherchiert:
Hsieh-Kao-Sandvik (J. Stat. Mech. (2013) P09001, arXiv:1302.2900) zeigen, dass
die C-eliminierte Paar-Schaetzung T_BKT(L1,L2) selbst noch eine sub-leading
logarithmische Drift traegt und zum thermodynamischen Limes extrapoliert werden
MUSS ("sub-leading logarithmic corrections have significant effects; previous
works underestimated T_BKT"). PHY032 lieferte die Paare ohne diesen Schritt.

### Added
- `src/260611 PHY034 honeycomb hks extrapolation v01.py`: rein analytische
  Re-Analyse der committed PHY032-Daten (KEIN neuer Monte-Carlo-Lauf,
  deterministisch). Reproduziert die PHY032-Paar-Schaetzer (0.6014/0.5917/
  0.5968) und extrapoliert die Verdopplungspaare (12,24)/(24,48) linear in der
  BKT-Variablen u=1/(ln Lc)^p zum Intercept L->inf.
  - **Befund:** im HKS-Standard (p=2, geom. Mittel) ergibt sich
    T_BKT = **0.5741** (+0.19% vs 0.573 / -0.33% vs 0.576) — der scheinbare
    +3%-Offset der kleinen L ist damit quantitativ als sub-leading-log-
    Finite-Size-Artefakt belegt, konsistent mit BEIDEN Referenzen
    (0.573 arXiv:2501.07388; 0.576(3) arXiv:2406.12076).
  - Ehrliche Doppel-Unsicherheit: Methoden-Systematik (Variablenwahl)
    [0.547, 0.583] + statistische 95%-CI [0.553, 0.595] (MC-Propagation der
    per-Paar Seed-Bootstrap-Streuung; die 2-Punkt-Extrapolation VERSTAERKT
    den Paar-Fehler ~3x — ehrlich ausgewiesen).
  - Caveat: nur 2 Verdopplungspaare -> Konsistenz-Check, KEINE Praezision;
    dichtere L-Leiter (>=3 Paare) ist der Praezisions-Follow-up (dank
    Kern-Vektorisierung guenstig).
- `tests/test_phy034_hks_extrapolation.py` (+12 Gates): Drift-Guard (embedded
  Gitter == committed PHY032-Report, Zeichen-genau geparst), Extrapolations-
  Orakel (rein quadratische Drift -> exakte Rekonstruktion; kubische Rest ->
  Bias-Reduktion), OLS-Intercept, statistische CI (deterministisch + Hebel),
  Befund-Gates (Primaer im Referenzband, Offset reduziert, Band/CI decken Ref).
- `results/260611 PHY034 honeycomb hks extrapolation report.txt`: Gate-Log.

## [2026-06-11] Selbst-Audit-Haertung — cliff_delta NaN-Treue + Doku-Abgleich

Folge-Haertung nach Selbst-Review der Vektorisierungs-Welle (2026-06-09).
Behebt eine beim Sortier-Rewrite von `cliff_delta` eingeschleppte
Korrektheits-Luecke und gleicht stale Doku-Zaehler sowie die README-Mess-Stand-
Kurzfassung an die bereits korrekten Detailtabellen an. **Keine Aenderung an
Physik, Konvention oder gemessenen Werten** — nur Doku-Konsistenz.

### Fixed
- `cliff_delta`: NaN-Treue wiederhergestellt. Der Sortier-/`searchsorted`-Pfad
  zaehlte NaN-Eingaben falsch (NaN sortiert ans Ende -> als groesster Wert
  mitgezaehlt), waehrend die fruehe strikte Doppelschleife jeden NaN-Vergleich
  als False behandelt (NaN traegt weder zu gt noch zu lt bei). Fix: NUR NaN aus
  den Paar-Zaehlungen filtern (inf bleibt drin und vergleicht normal), Nenner
  na*nb bleibt die volle Stichprobe -> wieder **bit-identisch** zur Doppel-
  schleife in ALLEN Faellen (NaN/inf/Gleichstand). Plus Guard fuer leere
  Stichprobe (kein ZeroDivision). Verifiziert per neuem Regressions-Gate
  `test_cliff_delta_nan_inf_match_scalar` (+ `_empty_is_safe`).

### Docs
- README/CHANGELOG-Zaehler aktualisiert (Testsuite **53/53**: 48 schnelle Gates
  + 5 slow) und die CHANGELOG-Beschreibung des `cliff_delta`-Rewrites auf den
  tatsaechlich gemergten Sortier-/Speicher-sicheren Stand korrigiert (war
  irrefuehrend als "numpy-Broadcast" beschrieben).
- BKT-Referenzkonstanten gegen Literatur web-rueckverifiziert (arXiv:2501.07388):
  square 0.89290(5), honeycomb 0.573, kagome 0.825 (rough estimate) bestaetigt.
- README-Mess-Stand-Zusammenfassung (Abschnitt "Evidenz") auf die maßgeblichen
  Best-Schaetzungen angeglichen: honeycomb **0.5917** CI[0.587,0.598] (PHY032
  groesstes L, supersedet die alte PHY031-Zahl 0.595) und kagome **0.8479**
  CI[0.8414,0.8507] (PHY033) ergaenzt; Report-Range PHY025-031 -> PHY025-033,
  Experiment-Serie PHY024-032 -> PHY024-033, "letzte Haertung" -> 2026-06-11.
  Die detaillierten PHY032/PHY033-Tabellen waren bereits korrekt; nur die
  Kurzfassung hinkte hinterher.

## [2026-06-09] Kern-Performance — vektorisierte Mess-Hotspots (physik-invariant)

Reine Performance-Optimierung des Kernmoduls (`phi_hex_core_v2`). **Keine
Aenderung an Physik, Konvention oder Mess-Stand.** Die fruehen skalaren
Python-Schleifen der beiden heissesten Mess-Pfade sind durch aequivalente
numpy-Vektorisierung ersetzt. Aequivalenz ist als blockierendes CI-Gate
festgepinnt (`tests/test_core_vectorization.py`, +8 Tests).

### Changed
- `helicity_terms` vektorisiert (gecachte Kanten-Index-/Verschiebungs-Arrays
  auf dem Gitter-Objekt, gitter-agnostisch -> Triangular **und** Honeycomb).
  Dieser Pfad wird im Wolff-Sampling **pro Messung** aufgerufen und dominiert
  die Laufzeit der grossen Laeufe (PHY030/031/032). Gemessen **~9x** schneller
  am honeycomb-Hot-Loop (L=24/48). Mathematisch identisch zur Schleife; die
  Differenz ist reine Gleitkomma-Summationsreihenfolge (~1e-13 relativ),
  unterhalb jeder berichteten Stelle -> bestehende Gate-Logs in `results/`
  bleiben gueltige Evidenz. Cache identitaets-invalidiert (haelt Referenzen auf
  die edges-/edge_disp-Listen; Umverdrahten baut die Arrays neu) - kein
  stale-Cache (Codex-Review P2).
- `cliff_delta` sortier-/rangbasiert (`np.searchsorted`, O((na+nb) log nb) Zeit,
  O(nb) Speicher) statt O(na*nb)-Doppelschleife. **Bit-identisch** (nur
  ganzzahlige strikte Paar-Vergleiche) und ohne die na*nb-Vergleichsmatrix zu
  materialisieren (kein OOM bei grossen Stichproben; Codex-Review P2).

### Added
- `tests/test_core_vectorization.py`: Aequivalenz-Gates gegen eine
  unabhaengige in-test skalare Referenz (helicity_terms: rtol 1e-10 ueber
  Triangular/Honeycomb + Messrichtungen + Cache-Konsistenz + Rewire-
  Invalidierung; cliff_delta: bit-identisch + Gleichstand/Extrem-Faelle).
  Eine Vorzeichen-/Index-Mutation bricht das Gate.

## [2026-06-09] PHY033 — kagome T_BKT (AP-3): per-Site Wolff + WM-Log-Fit + Sandvik-Paar + Seed-Bootstrap-CI

Schliesst die im README/CHANGELOG als offen markierte Luecke **T_BKT(kagome)**
(AP-3 der phi-hex-Gitter-Serie). Das Kagome-Gitter (eckenteilende Dreiecke,
z=4, 3 Sites/Einheitszelle) reiht sich konsistent zwischen Honeycomb (z=3,
~0.573) und Triangular (z=6, ~1.418) ein. Keine Aenderung am Kern-Physik-Code;
die WM-Fit- (PHY030 v02) und Seed-Bootstrap-Maschinerie (PHY032) werden 1:1
gitter-/methoden-agnostisch wiederverwendet (kein Reinvent).

### Added
- `src/260609 PHY033 kagome tbkt per-site v01.py`:
  - **Kagome-Torus** (`build_kagome_lattice`): N=3L^2 Knoten, 6L^2 Bonds (=2N),
    jeder Knoten exakt z=4; Bravais a1=(2,0)/a2=(1,sqrt3), 3-atomige Basis;
    6 distinkte unit-length-Bonds je Zelle (algebraisch + im Geometrie-Gate
    verifiziert). **Per-Site-T=0-Orakel Upsilon(0) = 1 J EXAKT** (Gate A,
    gemessen 1.000000), groessen-unabhaengig.
  - **T_BKT** via (A) Weber-Minnhagen Fixed-T-Log-Fit + (B) C-freie
    Sandvik-Paar-Schaetzung, beide mit einheitlich propagiertem
    **Seed-Bootstrap-CI** (+ Jackknife). L-Set **(12, 24, 36)**, N bis 3888
    (8GB-RAM-PC). Eigener RNG-Stream-Praefix (500+...), keine Kollision mit
    Honeycomb (400+...).
- `results/260609 PHY033 kagome tbkt per-site report.txt`: Gate-Evidenz,
  deterministisch (master_seed=42, n_seeds=6, n_measure=120, n_boot=2000),
  Laufzeit ~511s lokal.
- `tests/test_tbkt_kagome.py` (+9 schnelle, +1 slow): Geometrie-Orakel
  (Upsilon(0)=1, z=4, unit bonds, min-image-Bond-Konsistenz), Sandvik-Synthetik-
  Orakel (rekonstruiert T_true), Bandplausibilitaet (0.573<0.825<1.418),
  Smoke (Mini-Wolff -> NK-Crossing im Band).

### Mess-Ergebnis (ehrlich, NICHT auf Referenz getunt)
- **WM-Log-Fit: T_BKT(kagome) = 0.8479, CI[0.8414, 0.8507] -> +2.78% vs 0.825.**
- Sandvik-Paar (24,36): 0.8377, CI[0.8273, 0.8650] -> +1.54%; (12,36): 0.8410.
- Per-L NK-Crossings driften von oben (L=12: 0.8899 -> L=36: 0.8671) gegen die
  Referenz — erwartetes finite-size-Verhalten.
- **Caveat:** L bis 36 (lokal RAM-/zeit-limitiert; Referenz nutzt L=48..192).
  Die Referenz 0.825 ist selbst ein "rough estimate" (arXiv:2501.07388, Tab. 1).
  Rest-Bias ist erwartbar finite-size, NICHT methodisch.

### Verifiziert
- `pytest -m "not slow"` 38/38 PASS, volle Suite 43/43 (lokal 2026-06-09).
- `ruff check src` clean.

## [2026-06-07] PHY032 — honeycomb WM-Log-Fit + groessere L (AP-1) + einheitliche Seed-Bootstrap-CI (AP-2)

Schliesst die zwei im Audit (`Vero/Meta/AUDITS/2026-06-07_phi-hex-welle`)
priorisierten Arbeitspakete: (AP-1) die Weber-Minnhagen-Log-Fit-Methodik von
PHY030 v02 auch auf honeycomb anwenden + groessere L (12/24/48 statt 6/12/24),
und (AP-2) einheitliche propagierte Fehlerbalken (Seed-Bootstrap + Jackknife)
auf ALLE berichteten T_BKT-Schaetzer. Keine Aenderung am Kern-Physik-Code.

### Added
- `src/260607 PHY032 honeycomb wm-logfit bootstrap v01.py`:
  - **AP-1:** Weber-Minnhagen Fixed-T-Fit (A) + C-freie Sandvik-Paar (B) auf
    honeycomb, **1:1 die gitter-agnostischen Fit-Funktionen aus PHY030 v02**
    (`wm_form`/`fit_tbkt_fixedT`/`tbkt_pair_C_eliminated` — kein Reinvent,
    single source of truth). L-Set **(12, 24, 48)**, N bis 4608.
  - **AP-2:** `bootstrap_tbkt_over_seeds` (Perzentil-Bootstrap ueber die
    n_seeds-Replikate, deterministisch via `make_rng`) + `jackknife_tbkt_over_seeds`
    (leave-one-seed-out SE), gitter-/methoden-agnostisch auf JEDEN T_BKT-
    Schaetzer (Sandvik-Paar + WM-Fit) anwendbar. `measure_honeycomb_seedwise`
    behaelt die per-Seed-Upsilon-Werte (RNG-Stream-Vertrag identisch PHY031 v01).
  - **Beide Literaturwerte ausgewiesen (kein Kanon gekuert):** 0.573
    (arXiv:2501.07388) UND 0.576(3) (arXiv:2406.12076).
- `results/260607 PHY032 honeycomb wm-logfit bootstrap report.txt`:
  Gate-Evidenz, deterministisch (master_seed=42, n_boot=2000 seed=42).
- `tests/test_tbkt_honeycomb_bootstrap.py` (+9 schnelle, +1 slow): Bootstrap-
  Orakel (CI ueberdeckt bekanntes T_true; degenerierter Estimator -> None-CI =
  Silent-Failure-Gate; Determinismus), Jackknife-Orakel (SE=0 bei identischen
  Seeds), Estimator-Verdrahtung (WM-Fit rekonstruiert T_true; Rand-Minimum ->
  None), Repro gegen PHY031 v01 (per-Seed-Mittel bit-identisch, slow).

### Result (Evidenz: `results/260607 PHY032 honeycomb wm-logfit bootstrap report.txt`)
| Methode | T_BKT(honeycomb) | vs 0.573 | vs 0.576(3) |
|---|---|---|---|
| Sandvik-Paar (24,48) — **groesstes L** | **0.5917** CI[0.587,0.598] | +3.27% | +2.73% |
| Sandvik-Paar (12,48) | 0.5968 CI[0.590,0.598] | +4.15% | +3.60% |
| Sandvik-Paar (12,24) | 0.6014 CI[0.599,0.610] | +4.95% | +4.41% |
| Weber-Minnhagen Fixed-T-Fit (alle L, argmin@0.5975) | 0.5964 CI[0.594,0.599] | +4.08% | +3.54% |
| PHY031 v01 Paar (12,24) — superseded | 0.595 | +3.90% | — |

**Befund (ehrlich, NICHT getunt):** Groesseres L senkt den Sandvik-Paar-Bias
monoton (Paar(24,48)=+3.27% < Paar(12,24)=+4.95%) — die Audit-Hypothese
bestaetigt sich (Praezedenz triangular). Der Rest-Bias bei lokal-vertretbaren
L (max 48 auf 8GB-RAM-PC; Referenz-Studien L=48..192 / 8..128) ist erwartbar
finite-size-dominiert, nicht methodisch. Die Seed-Bootstrap-CIs erfassen die
Seed-Streuung (NICHT den finite-size-Bias) und ueberdecken 0.573/0.576 NICHT
-> der Rest-Abstand ist reales finite-size. Der WM-Fit (0.5964) liegt hier -
anders als bei triangular - **nicht** unter dem groessten Paar-Schaetzer; bei
nur drei kleinen L sind sub-leading Log-Korrekturen eine reale Praezisions-
Grenze. Gate A (T->0): Upsilon(0)=0.750000 EXAKT. Testsuite 33/33 PASS.

## [2026-06-07] PHY031 — T_BKT(honeycomb) gemessen + Lint vollstaendig

Schliesst die als "offen" markierte Luecke T_BKT(honeycomb) und zieht die
Lint-Baseline ohne Ausnahmen auf den ruff-Default-Regelsatz (E4/E7/E9 + F,
inkl. E701/E702) durch. (Praezisierung: das ist die ruff-Default-Auswahl,
NICHT das gesamte pycodestyle-Regelwerk, das auch E1/E2/E3/E5 + W umfasst.)

### Added
- `src/260607 PHY031 honeycomb tbkt per-site v01.py`: T_BKT(honeycomb) per-Site.
  Honeycomb-Torus (2-atomige Basis A/B, z=3, N=2L^2), gitter-agnostische
  Wolff-Pipeline (wiederverwendet PHY026 `wolff_sweep` + core-Helicity), C-freie
  Sandvik-Paar-Schaetzung (L,2L) am Weber-Minnhagen-Punkt + per-L NK-Crossings.
- `results/260607 PHY031 honeycomb tbkt per-site report.txt`: Gate-Evidenz
  (deterministisch seed=42).
- `tests/test_tbkt_honeycomb.py` (+8): Geometrie-Orakel `Upsilon(0)=3/4 J`
  (analytisch exakt, z=3, groessen-unabhaengig), Koordinations-/Bondlaengen-
  Check, Sandvik-Synthetik-Orakel (rekonstruiert bekanntes T_true, fails-
  before-faehig) + slow Crossing-Smoke. conftest/SOURCES.md ergaenzt.

### Result (Evidenz: `results/260607 PHY031 honeycomb tbkt per-site report.txt`)
| Methode | T_BKT(honeycomb) | Abw. vs 0.573 |
|---|---|---|
| Sandvik-Paar (L=12,24), C-frei | **0.595** | +3.90% |
| Sandvik-Paar (L=6,12), C-frei | 0.602 | +5.06% |
| per-L NK-Crossing L=24 | 0.628 | +9.53% |
| per-L NK-Crossing L=6 | 0.678 | +18.31% |

Gate A (perfekt ausgerichtet, T->0): `Upsilon(0) = 0.750000` EXAKT (analytischer
per-Site-Spinwellen-Grenzwert 3/4 J; vgl. Dreieck 3/2, Quadrat 1). Die per-L-
Crossings driften monoton von oben gegen die Referenz 0.573 (textbook BKT-
Finite-Size); das groesste Sandvik-Paar (12,24) verankert T_BKT C-frei auf
+3.9%. Bei kleinen L ehrlich ausgewiesene Finite-Size-Grenze.

### Changed
- `ruff.toml`: E701/E702-Ignore entfernt — die kompakten `clean()`-JSON-
  Serialisierer (core/PHY026-029) + inline-`;`-Statements (PHY028/029) sind
  auf die mehrzeilige Form (wie PHY030/031 `_clean`) ausformatiert; der Stack
  ist jetzt gegen den ruff-Default-Regelsatz (E4/E7/E9 + F) ohne Ausnahmen
  sauber (verhaltensneutral).

## [2026-06-07] Code-Review-Haertung — CI-Test-Gating, Lint-Baseline, Dead-Code

Best-Practice-Welle (GitHub-Actions/pytest + ruff), keine Physik-Aenderung.
Mess-Zahlen unveraendert.

### Added
- `.github/workflows/ci.yml`: neuer `test`-Job laeuft die schnellen
  Korrektheits-Gates (`pytest -m "not slow"`, 13 Tests) ueber die Matrix
  Python 3.10/3.11/3.12 (`fail-fast: false`, pip-Cache). Bisher lief in CI
  KEIN Test — die Physik-Korrektheits-Gates konnten Regressionen nicht
  fangen (Luecke gegen das Reality-Anchor-Prinzip).
- `requirements-dev.txt`: reproduzierbare Dev-/CI-Abhaengigkeiten (numpy/
  scipy/pytest/ruff), Cache-Key-Quelle fuer `setup-python`.
- `ruff.toml`: explizite Lint-Baseline (die der CI-Kommentar als naechsten
  Schritt ankuendigte). E701/E702 bewusst ignoriert (intentionaler kompakter
  Stil der JSON-`clean()`-Serialisierer und der Acklam-`_norm_ppf`).

### Changed
- `ci.yml` ruff-Schritt von non-blocking (`|| true`) auf **blockierend**;
  Lint-Job getrennt vom Test-Job.
- README/Status: Testanzahl ehrlich von "14/14" auf **15/15** korrigiert
  (lokal verifiziert 2026-06-07; pytest sammelt 15 Items — die
  parametrisierte WM-Orakel-Funktion zaehlt 3-fach).

### Fixed (Dead-Code, ruff F401/F841/F541/E401 — verhaltensneutral)
- `core` `bca_bootstrap_ci`: ungenutzte `combined`/`full` entfernt.
- Ungenutzte Importe/Variablen in PHY026/PHY027/PHY028/PHY029, PHY024_R0,
  phy017 (tote `typing`-Importe, leerer f-string, Multi-Import-Zeile).
- Provenance: Aenderungen sind repo-native Reviews (Praezedenz PR #1);
  `SOURCES.md`-Eintraege bleiben unangetastet (append-only Lineage).

## [2026-06-04] PHY030 v02 — Weber-Minnhagen-Log-Korrektur-Fit (SOTA-Praezisierung)

Praeziserer T_BKT-Punktschaetzer ergaenzend zu den konservativen v01-Schranken.
v01 bleibt unveraendert gueltig.

### Added
- `src/260604 PHY030 triangular tbkt per-site v02 wm-logfit.py`: T_BKT via
  Weber-Minnhagen-Finite-Size-Form `Υ(T_BKT,L) = (2 T_BKT/π)·(1 + 1/(2 ln L + C))`
  (Weber & Minnhagen, Phys. Rev. B 37, 5986(R) (1988); Methodik arXiv:1302.2900,
  arXiv:2406.12076). Zwei Auswertungen derselben Wolff-Daten:
  - **(A) Fixed-T-Least-Squares:** je T 1-Parameter-Fit (C) gewichtet 1/sem^2;
    `T_BKT = argmin_T chi^2(T)`, parabolische Verfeinerung, 1-sigma aus chi^2_min+1.
  - **(B) Paar-C-Elimination** (C-frei, arXiv:1302.2900): T_BKT(L1,L2) via
    `1/R(T,L1) − 1/R(T,L2) = 2 ln(L2/L1)`.
  - Gleiche Pipeline/Params wie v01 (radii 4/6/9, n_measure=400, n_burn=300,
    n_seeds=4, master_seed=42), feineres T-Gitter (Δ=0.01, 1.36–1.46).
- `tests/test_tbkt_wm_logfit.py` (+7 Tests): Synthetik-Orakel (rekonstruiert
  bekanntes T_true aus WM-konformen Daten, fails-before-faehig) + Mini-Smoke.

### Result (Evidenz: `results/260604 PHY030 v02 wm-logfit report.txt`)
| Methode | T_BKT | Abw. vs 1.418 |
|---|---|---|
| v02 WM-Fit (A) | **1.4007 ± 0.0081** | −1.22% |
| v02 Paar-Mittel (B) | 1.3801 | −2.67% |
| v01 obere Schranke (L=19-Crossing) | 1.456 | +2.68% |
| v01 untere Schranke (1/lnL-Extrap.) | 1.382 | −2.54% |

Der WM-Fit liegt naeher an der Referenz als beide v01-Schranken (Gate <3% PASS),
Residuen je L < 0.002. Beide v02-Schaetzer liegen knapp UNTER 1.418 — bei nur
drei kleinen Gittern (L=9..19) sind sub-leading Log-Korrekturen eine reale
Praezisions-Grenze (arXiv:1302.2900), ehrlich ausgewiesen. Testsuite 14/14 PASS.

## [2026-06-04] Helicity per-Site + T_BKT-Neumessung

Wissenschafts-Audit 2026-06-04 (Befunde S2/S3), Marco-Entscheid 2026-06-04.

### Changed (KONVENTIONSWECHSEL — BREAKING fuer Mess-Zahlen)
- **Helicity-Modulus jetzt per-Site normiert** (Division durch Site-Zahl N)
  statt durch die FLAECHE A = N·√3/2 (Audit S2).
  - Spinwellen-Grenzwert Dreiecksgitter: **Υ(0) = 1.5 J** (vorher J·√3 ≈ 1.732).
  - Literatur-Standard (arXiv:2406.12076); konsistent mit der per-Site-Normierung
    in PHY028 (Quadratgitter, Υ(0)=1.0 J).
  - BKT-Sprung-Kriterium unveraendert: Nelson-Kosterlitz Υ(T_BKT) = 2·T_BKT/π.
- `helicity_from_ensemble` (core): Parameter `area_per_site` entfernt; teilt nun
  durch `n_nodes`.
- `validation_gates` (core): T_BKT-Toleranz `tol_T_bkt_rel` 0.15 → **0.03** geschaerft.
- PHY026 Teil-3-Gate: Referenz `J·√3` → `1.5·J` (per-Site).
- `T_BKT_REFERENCE` (core): Provenance arXiv:2501.07388 ergaenzt; honeycomb 0.575 → 0.573.

### Added
- `src/260604 PHY030 triangular tbkt per-site v01.py` — T_BKT(triangular)-
  Neumessung (Wolff + Nelson-Kosterlitz-Crossing, per-Site).
- `results/260604 PHY030 triangular tbkt per-site report.txt` — Gate-Evidenz.
- `tests/` — Korrektheits-Gates (pytest):
  - `test_helicity_per_site.py` — Υ(T→0)=1.5J, tol 0.03, groessen-unabhaengig.
  - `test_cross_validation_core_phy028.py` — core↔PHY028 gemeinsame per-Site-Defn (S3).
  - `test_tbkt_triangular.py` — NK-Crossing im physikalischen Band.
  - `conftest.py` — Modul-Loader fuer die Engine-Dateien mit Leerzeichen.
- `pytest.ini` — slow-Marker.

### Mess-Stand T_BKT (per-Site, NEU; ersetzt alle frueheren Zahlen)
Wolff-Sampling Dreiecks-Torus, L=9/13/19, n_measure=400, n_seeds=4, seed=42:

| Gitter | T_BKT (per-Site) | Referenz (arXiv:2501.07388) | Abweichung |
|---|---|---|---|
| triangular | ~1.42 ± 0.04 (L=19-Crossing 1.456; 1/lnL-Extrap. 1.382) | 1.418 | Ref liegt zwischen den Schaetzern |
| square | 0.893 (PHY028, V&V Sandvik-Paar) | 0.893 | <1% |
| honeycomb | nicht neu gemessen | 0.573 | offen |

Die Per-L-Crossings driften mit wachsendem L monoton von oben (1.483 → 1.472
→ 1.456) gegen die Referenz; die 1/ln(L)-Extrapolation liefert die untere
Schranke (1.382). Der Referenzwert 1.418 liegt zwischen beiden — physikalisch
konsistente BKT-Konvergenz. Unsicherheit ehrlich: kleine L + endliche
Wolff-Statistik; ein engeres 3%-Resultat braucht groessere L.

### Superseded
- Alle vor 2026-06-04 publizierten T_BKT-Zahlen, die auf der Flaechen-
  Normierung beruhen (Faktor √3/(2·… ) zu hoch, ~15% T_BKT-Ueberschaetzung).
- PHY026-Report-Aussage "Υ(T→0) = J·√3 = 1.732" — ersetzt durch 1.5·J per-Site.

## [2026-06-04] P0 edges-Fix (PR #1)
- `edges = sorted(edges_set)` im open-boundary-Pfad restauriert (war beim
  v2.0→v2.2-Hardening geloescht; Default-Selbsttest lief as-shipped nie). Audit S1.

## [2026-06-04] Initial-Anlage
- Forschungs-Repo-Schablone, SHA-Provenance in SOURCES.md, Haertungs-Welle (CI/SHA-Pins).
