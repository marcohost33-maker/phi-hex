# SOURCES.md — phi-hex (Integritaets-Wahrheit; urspruenglich _SOURCES_raw.md, Staging 2026-06-04)

> **Pfad-Entschaerfung 2026-08-26.** Die Quelle-Spalte trug bis dahin vollstaendige
> lokale Pfade des Arbeitsrechners (Benutzername, Cloud-Ordner). In einem oeffentlichen
> Repo ist das eine unnoetige Preisgabe, ohne Nutzen fuer die Nachvollziehbarkeit.
> Die maschinen-spezifischen Praefixe sind daher durch Platzhalter ersetzt
> (`<staging-drive>`, `<staging-lokal>`, `<staging-repos>`); Laufwerksbuchstabe,
> Projektordner und Dateiname bleiben stehen. **Die SHA-256-Praefixe und damit das
> Integritaets-Gate sind davon nicht beruehrt** — `tests/test_sources_integrity.py`
> hasht Repo-Blobs, die Quelle-Spalte dient dort nur der Plattform-Erkennung
> (Windows-Zeile ja/nein), die durch den erhaltenen Laufwerksbuchstaben unveraendert
> bleibt (166 Zeilen, 28 Windows-Zeilen vor wie nach der Aenderung).
> Die Aenderung heilt **nicht** die Vergangenheit: die alten Pfade stehen weiterhin
> in der Git-Historie dieses oeffentlichen Repos.


| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 43B2FDBAE7B5B2F2 | 2026-06-02 12:15 | src | G:\<staging-drive>\0Phi Hex\260602 PHI HEX core v2 2 hardened.py |
| FFC892838CFECAE4 | 2026-06-02 11:24 | archive | G:\<staging-drive>\0Phi Hex\260602 PHI HEX core v2 0 hardened.py |
| DCE5CB6C95A8D0A4 | 2026-06-02 12:16 | results | G:\<staging-drive>\0Phi Hex\260602 PHY025 fss report v02.txt |
| 52C986DD1902A28F | 2026-06-02 16:04 | src | G:\<staging-drive>\0Phi Hex\260602 PHY026 wolff cluster v01.py |
| C90447EDC7E22A31 | 2026-06-02 16:04 | src | G:\<staging-drive>\0Phi Hex\260602 PHY027 precision fss v01.py |
| 0AD5B381DF189D6B | 2026-06-02 17:25 | src | G:\<staging-drive>\0Phi Hex\260602 PHY028 square validation v01.py |
| 01298D5B551BE783 | 2026-06-02 17:25 | src | G:\<staging-drive>\0Phi Hex\260602 PHY029 triangular sandvik v01.py |
| 3468FAA595DAEF59 | 2026-05-27 10:05 | src | G:\<staging-drive>\0Phi Hex\phy017 validation kernel v1 3 1.py |
| 1038455013775218 | 2026-06-02 12:15 | spec | G:\<staging-drive>\0Phi Hex\260602 PHI HEX phy025 fss v02.md |
| 3A75F76F2B2334CE | 2026-06-02 16:03 | spec | G:\<staging-drive>\0Phi Hex\260602 PHI HEX phy026 phy027 v01.md |
| 25A674650AB63E93 | 2026-06-02 17:24 | spec | G:\<staging-drive>\0Phi Hex\260602 PHI HEX audit 4responses v01.md |
| 13FEDD10F96660A4 | 2026-06-02 15:12 | spec | G:\<staging-drive>\0Phi Hex\Research Report.md |
| D7650C4BC927EFE8 | 2026-05-26 21:39 | spec | G:\<staging-drive>\0Phi Hex\Phi-Hex Theory Meta-Analysis_ Constructal Law, Fisher Information, and Madelung Hydrodynamics on N=6.md |
| 9DA595C33D1B870A | 2026-06-02 16:04 | results | G:\<staging-drive>\0Phi Hex\260602 PHY026 wolff report.txt |
| 084E43A3F45BA0F0 | 2026-06-02 16:04 | results | G:\<staging-drive>\0Phi Hex\260602 PHY027 fss report.txt |
| 73C8810C093BAA73 | 2026-06-02 17:25 | results | G:\<staging-drive>\0Phi Hex\260602 PHY028 square report.txt |
| C49029C0306DA1F0 | 2026-06-02 11:24 | results | G:\<staging-drive>\0Phi Hex\260602 PHI HEX core v2 selftest report.txt |
| 70B69809B0C1D42E | 2026-06-02 00:32 | src\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R2_PeriodicHoneycomb_XY_PhiHex_v01.py |
| E62082D9A9D52ACF | 2026-06-02 00:32 | src\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R0_XY_PhiHex_Reference_v01.py |
| 4F6BA8E031F7AD9E | 2026-06-02 00:32 | spec\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R2_PeriodicHoneycomb_Spec_v01.md |
| 3C35D778767973D8 | 2026-06-02 00:32 | spec\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R0_XY_PhiHex_Spec_v01.md |
| 42514FBEEDA28C24 | 2026-06-02 00:32 | spec\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R1_HardeningPatch_v02.md |
| FD94D780D24ABA83 | 2026-06-02 00:32 | results\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R1mini_Analysis_v01.md |
| CCA77AD852A9264A | 2026-06-02 00:32 | spec\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R0_XY_PhiHex_Runbook_v01.md |
| 784DF60DF50084C0 | 2026-06-02 00:32 | spec\phy024 | C:\<staging-lokal>\Universe 2.0\Hqstphi Hex\PHY024_R2_Runbook_v01.md |
| 74A93CB521DA4AF2 | 2026-06-04 | src | repo-native (Branch claude/helicity-per-site, Audit S2; KEINE Drive-Quelle) — PHY030 T_BKT per-Site |
| 40ACCA3C4A63EB6B | 2026-06-04 | results | repo-native (Gate-Evidenz PHY030, deterministisch seed=42; KEINE Drive-Quelle) |
| 6D13EEB42035B461 | 2026-06-04 16:20 | src | C:\<staging-repos>\phi-hex\src\260604 PHY030 triangular tbkt per-site v01.py (v2: __main__-Defaults = Report-Params, Equalita-Auflage 2026-06-04) |
| 577DE1E3345038C9 | 2026-06-04 | src | repo-native (PHY030 v02 Weber-Minnhagen-Log-Fit; Methodik arXiv:1302.2900 + Weber&Minnhagen PRB 37,5986(R)(1988); KEINE Drive-Quelle) |
| B9D82736BBE2595B | 2026-06-04 | tests | repo-native (Synthetik-Orakel + Smoke fuer PHY030 v02 WM-Log-Fit; KEINE Drive-Quelle) |
| 06D49F65483D2FEB | 2026-06-04 | results | repo-native (Gate-Evidenz PHY030 v02 WM-Log-Fit, deterministisch seed=42; KEINE Drive-Quelle) |
| DDAB86BD905BD88F | 2026-06-04 17:42 | src | C:\<staging-repos>\phi-hex\src\260604 PHY030 triangular tbkt per-site v02 wm-logfit.py (v02b: Mutations-Guard als CI-Test + wm_form single-source, Equalita-Auflage) |
| E48C1B736B0F58CB | 2026-06-04 17:41 | tests | C:\<staging-repos>\phi-hex\tests\test_tbkt_wm_logfit.py (v02b: Mutations-Guard als CI-Test + wm_form single-source, Equalita-Auflage) |
| 13BCBD96960F233A | 2026-06-07 | src | repo-native (PHY031 T_BKT honeycomb per-Site v01; Wolff + Sandvik-Paar + NK-Crossing; Ref arXiv:2501.07388; KEINE Drive-Quelle) |
| FE5B9AC917FF28AE | 2026-06-07 | results | repo-native (Gate-Evidenz PHY031 honeycomb, deterministisch seed=42; KEINE Drive-Quelle) |
| 3FC5DB6EF124D21E | 2026-06-07 | tests | repo-native (Geometrie-Orakel Upsilon(0)=3/4 + Sandvik-Synthetik-Orakel + Smoke fuer PHY031; KEINE Drive-Quelle) |
| 5B21C39787765E78 | 2026-06-07 | src | repo-native (PHY032 honeycomb WM-Log-Fit + groessere L (AP-1) + Seed-Bootstrap/Jackknife-CI (AP-2); WM-Fit-Kern 1:1 aus PHY030 v02; Ref arXiv:2501.07388 + arXiv:2406.12076; KEINE Drive-Quelle) |
| FE09590499875FF7 | 2026-06-07 | results | repo-native (Gate-Evidenz PHY032 honeycomb, deterministisch seed=42, n_boot=2000 seed=42; KEINE Drive-Quelle) |
| D78B3D2C8DBB1A4D | 2026-06-07 | tests | repo-native (Bootstrap-/Jackknife-Orakel + Estimator-Verdrahtung + Repro-gegen-PHY031 fuer PHY032; KEINE Drive-Quelle) |
| 34E2DBB28702618D | 2026-06-09 | src | repo-native (PHY033 T_BKT kagome per-Site v01; Kagome-Torus z=4 N=3L^2 Upsilon(0)=1 exakt; WM-Log-Fit (A) + Sandvik-Paar (B) + Seed-Bootstrap-CI; WM-/Bootstrap-Kern 1:1 aus PHY030 v02 + PHY032; Ref arXiv:2501.07388 Tab.1; KEINE Drive-Quelle) |
| 804F71EFAE465181 | 2026-06-09 | results | repo-native (Gate-Evidenz PHY033 kagome, deterministisch master_seed=42 n_seeds=6 n_measure=120 n_boot=2000; KEINE Drive-Quelle) |
| 401D99A49ABAB6ED | 2026-06-09 | tests | repo-native (Geometrie-Orakel Upsilon(0)=1 + z=4 + min-image-Bond-Konsistenz + Sandvik-Synthetik-Orakel + Smoke fuer PHY033; KEINE Drive-Quelle) |
| CCFD1E49185C9870 | 2026-06-09 | tests | repo-native (Aequivalenz-Gates Kern-Vektorisierung helicity_terms/cliff_delta + NaN-Treue; KEINE Drive-Quelle) |
| 850FE6BDE487D9A0 | 2026-06-11 | src | repo-native (PHY034 HKS-L->inf-Extrapolation honeycomb, analytisch auf PHY032-Daten; Methodik arXiv:1302.2900; KEINE Drive-Quelle) |
| 668F47E9BF792C82 | 2026-06-11 | tests | repo-native (Drift-Guard + Extrapolations-Orakel + statistische CI fuer PHY034; KEINE Drive-Quelle) |
| 46A227ECF9E12BF6 | 2026-06-11 | results | repo-native (Gate-Evidenz PHY034, deterministisch, kein RNG; KEINE Drive-Quelle) |
| C844CFC0CB04570C | 2026-06-11 | src | repo-native (PHY035 dichte L-Leiter L<=32, Negativ-Result falsifiziert PHY034-2-Punkt-Lesart; KEINE Drive-Quelle) |
| A59183B16D6D14BC | 2026-06-11 | tests | repo-native (Geometrie-/Wiring-Orakel + Mini-Wolff-Smoke fuer PHY035; KEINE Drive-Quelle) |
| 012BFCFFB42C651A | 2026-06-11 | results | repo-native (Gate-Evidenz PHY035 honeycomb L<=32, master_seed=42 n_seeds=8; KEINE Drive-Quelle) |
| BD12CE379D11DBFA | 2026-06-11 | src | repo-native (PHY036 grosse L-Leiter L<=64; Negativ-Result: L stabilisiert nicht; KEINE Drive-Quelle) |
| FF45D3E4B9CD2856 | 2026-06-11 | tests | repo-native (Konfig-/Geometrie-Gate fuer PHY036; KEINE Drive-Quelle) |
| 69A368C9BC0BD68F | 2026-06-11 | results | repo-native (Gate-Evidenz PHY036 honeycomb L<=64, master_seed=42 n_seeds=8; KEINE Drive-Quelle) |
| 745FCCA7CE50410C | 2026-06-11 | src | repo-native (PHY037 HKS gitter-uebergreifend, parst committed PHY030/032/033-Reports; KEINE Drive-Quelle) |
| 439A3C595DFE3014 | 2026-06-11 | tests | repo-native (Drift-Guard + Regressions-Pins + Verdikt-Gate fuer PHY037; KEINE Drive-Quelle) |
| D32968FD72F1908A | 2026-06-11 | results | repo-native (Gate-Evidenz PHY037 cross-lattice, rein analytisch; KEINE Drive-Quelle) |
| 8F399CBCE7B28559 | 2026-06-12 | src | repo-native (PHY038 Hochstatistik-HKS honeycomb L<=64 n_seeds=16 n_measure=240; KEINE Drive-Quelle) |
| D650EC6A5A08AADC | 2026-06-12 | spec | repo-native (Methoden-Spec HKS-T_BKT-Extrapolation + ehrliche Bilanz PHY034-038; Methodik arXiv:1302.2900; KEINE Drive-Quelle) |
| C33EC2394742673D | 2026-06-12 | tests | repo-native (Konfig-/Geometrie-Gate fuer PHY038 Hochstatistik; KEINE Drive-Quelle) |
| 0F892A187F181AF1 | 2026-06-12 | results | repo-native (Gate-Evidenz PHY038 honeycomb L<=64 n_seeds=16 n_measure=240, master_seed=42; KEINE Drive-Quelle) |
| 76E11AAF96595EA6 | 2026-06-16 | src | repo-native (PHY039 4.-Ordnungs-Helicity-Modul Y4=F^(4)/N; Erst-Prinzipien-Herleitung + numerisches Orakel; Methode Minnhagen&Kim PRB 67,172509(2003)=cond-mat/0304226; Best-Practice-Ref arXiv:2406.12076; KEINE Drive-Quelle) |
| C78EFC95A9501F93 | 2026-06-16 | tests | repo-native (Estimator-Orakel-Gate (4. Ableitung exakte freie Energie) + reduced/full-Aequivalenz + Wiring + Dip-Scheitel-Gate fuer PHY039; KEINE Drive-Quelle) |
| 0C56953B89615AF7 | 2026-06-16 | results | repo-native (Gate-Evidenz PHY039 square-Goldstandard, master_seed=42 n_seeds=12 n_measure=1500 L in {8,16,24}; KEINE Drive-Quelle) |
| 122DE4C21FD8A434 | 2026-06-16 | spec | repo-native (Methoden-Spec 4.-Ordnungs-Helicity-Modul: Herleitung, Orakel, ehrliche Bilanz, Wang-Landau als naechste Stufe; KEINE Drive-Quelle) |
| B5BC77D9F5166D0F | 2026-06-17 | src | repo-native (PHY039 v01b HAERTUNG: Direction-Averaging x+y (~1/sqrt(2) Varianz); supersedet 76E11AAF96595EA6; KEINE Drive-Quelle) |
| 99DEED878B6A5BFA | 2026-06-17 | results | repo-native (Gate-Evidenz PHY039 v01b richtungsgemittelt, L=16-Dip 0.9316 +4.34%; supersedet 0C56953B89615AF7; master_seed=42; KEINE Drive-Quelle) |
| 02F70F1743C58630 | 2026-06-17 | spec | repo-native (PHY039-Spec-Update: richtungsgemittelte Dip-Lage + Mess-Richtungs-Sensitivitaet; supersedet 122DE4C21FD8A434; KEINE Drive-Quelle) |
| 1B36F10F747DBF6B | 2026-06-17 | src | repo-native (PHY040 Wang-Landau-entropischer Helicity-Modul; WL-g(E) (PRL 86,2050(2001)) + 1/t (B&P JCP 127,184105(2007)) + mikrokan. Produktion + kanon. Rueckgewichtung -> glatte Y2(T)/Y4(T); gegen Wolff validiert; KEINE Drive-Quelle) |
| DCD917FC5ADB9F95 | 2026-06-17 | tests | repo-native (MC-freie Gates fuer PHY040: kanon. Rueckgewichtung (2-Niveau-Boltzmann), Y2/Y4-Verdrahtung, C-eliminiertes Paar auf synthetischen WM-Kurven; KEINE Drive-Quelle) |
| E479797E546F20F0 | 2026-06-17 | results | repo-native (Gate-Evidenz PHY040 square-Goldstandard, seed=42, L in {12,16,24} lnf_final=2e-4 prod_sweeps=30000; OVERALL=PASS; KEINE Drive-Quelle) |
| 36D9EB479546B785 | 2026-06-17 | spec | repo-native (Methoden-Spec Wang-Landau-entropischer Helicity: WL/1t, Produktionsphase, Rueckgewichtung, Statistik- vs finite-size-Limit-Trennung; KEINE Drive-Quelle) |
| 1ED8931CBD0FF57F | 2026-07-02 | src | repo-native (PHY041 WL-entropischer Helicity auf honeycomb: gitter-agnostischer 18x-Kernel (Block-RNG/skalar), echte B&P-1/t-Phase (JCP 127,184105(2007)), Auto-Fenster aus Wolff-Ankern, Leak-Gate; Analyse-Primitiven 1:1 PHY040; Methodik-Vorbild arXiv:2406.12076; KEINE Drive-Quelle) |
| F29ECAC13EF7F72D | 2026-07-02 | tests | repo-native (Gates fuer PHY041: Aggregat-Orakel Y2(0)=3/4 exakt, lokale dE==volle Energie, Fenster-/Floor-Logik, Leak-Mass, PHY032-Drift-Guard-Parser zeichengenau, Paar-Wiring honeycomb-Band, slow WL-Smoke; KEINE Drive-Quelle) |
| BE7B703D270732F2 | 2026-07-02 | results | repo-native (Gate-Evidenz PHY041 honeycomb L in {12,16,24}, master_seed=42, lnf_final=1e-5, prod_sweeps=30000; OVERALL=PASS; VAL-A Wolff dE<=0.009/dY2<=0.010, VAL-B 16/16 PHY032-Gitterpunkte ok, Leak 1.6e-10; Paare 0.5951/0.6029/0.6087; KEINE Drive-Quelle) |
| 386A9752D410E844 | 2026-07-02 | spec | repo-native (Methoden-Spec PHY041: Delta zu PHY040 (B&P-1/t-Korrektur, Auto-Fenster, Leak-Gate), zweifacher Validierungs-Vertrag, ehrliche Bilanz, naechste Stufe L=32/48+FSS; KEINE Drive-Quelle) |
| E0C81556E926946D | 2026-07-06 | spec | repo-native (Methoden-Spec PHY042: honeycomb WL-FSS L=24/32/48, deterministische PHY041-Bruecke, getrennte Y2/Y4-Kanaele, Multi-Walker-Systematik, Gate-Vertrag; KEINE Drive-Quelle) |
| 0C964B3567E039FD | 2026-07-06 | src | repo-native (PHY042 honeycomb WL-FSS L=24/32/48: Kernel+Analyse 1:1 aus PHY041/PHY040, skalierte Produktion max(30000,60*nbins), 3 g(E)-Walker L=32 (Streams 90000+1000w), parallele (L,walker)-Jobs deterministisch je (seed,stream); KEINE Drive-Quelle) |
| 50820093FC34DB50 | 2026-07-06 | tests | repo-native (MC-freie Gates fuer PHY042: prod-Skalierungs-Vertrag, Stream-Kollisionsfreiheit, T-Gitter-Bruecke, PHY041-Report-Drift-Guard (Paar-Tabelle+Y4-Dip zeichengenau), Referenzband-Konsistenz, slow Job-Smoke L=8; KEINE Drive-Quelle) |
| 8600E4296F5EE769 | 2026-07-06 | spec | repo-native (PHY042-Spec v01b HAERTUNG nach Lauf 1: Multi-Walker an L=32 UND 48, Walker-Mittel-Kurven, Validitaets-Domaene aus Walker-Spread, Paar-Quotierbarkeit, Coverage-Massen-Gate, NR-PHY042-01..03; supersedet E0C81556E926946D; KEINE Drive-Quelle) |
| B077389971FF455F | 2026-07-06 | src | repo-native (PHY042 v01b HAERTUNG: Lauf-1-Negativ-Result (Y2 sampler-limitiert T>~0.60 bei L>=32) -> Walker-Mittel-Hauptanalyse, _validity_domain, _uncovered_mass-Gate, Paar-Quotierbarkeit ueber Walker-Kombos; supersedet 0C964B3567E039FD; KEINE Drive-Quelle) |
| BD614CA66088D13B | 2026-07-06 | tests | repo-native (PHY042-Tests v01b: +Validitaets-Domaenen-Gate (zusammenhaengend ab unterem Rand) + Coverage-Massen-2-Bin-Boltzmann-Orakel; supersedet 50820093FC34DB50; KEINE Drive-Quelle) |

## Integritaets-Audit 2026-07-07 — committed-Bytes-Nachtrag (append-only)

Audit-Methode: SHA-256 ueber die exakt committeten Bytes am jeweiligen HEAD
(Merge-Commit), 16-Zeichen-Anzeige-Praefix wie oben. Fuer Alt-Eintraege der
Staging-Tabelle gelten CRLF/LF-Varianten als Match (Windows-Staging vs.
Git-Checkout). Befund des Audits: 25 aktuell committete Dateien waren nicht
byte-genau durch eine Zeile gedeckt — 11 davon durch spaetere PR-Modifikation
nach korrektem Erst-Eintrag (Klasse `stand`), 14 ohne jemals passenden
Byte-Match bzw. ganz ohne Eintrag (Klasse `korrektur`; Erst-Hashes wurden
offenbar auf Staging-Staenden vor Review-Fixes berechnet). Die Alt-Zeilen
bleiben unveraendert als Staging-Lineage stehen; die folgenden Zeilen pinnen
den committeten Stand. Ab jetzt maschinell erzwungen durch
`tests/test_sources_integrity.py` (schnelles CI-Gate): jede committete Datei
unter `src/ tests/ spec/ results/ archive/` braucht eine byte-genau passende
Zeile; bei Aenderung einer Datei wird hier eine neue Zeile angehaengt
(append-only, letzte Zeile pro Pfad gewinnt).

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 19A9CE3C799401DB | 2026-07-07 18:28 | results | repo-native: `results/260707 PHY042 honeycomb wl-fss L24-32-48 gate report.json` (Issue #21; SHA-256 voll: `19a9ce3c799401dbb55e519c09b390bee9dfbe23792f99b2e7c650c3eeefa3cf`, berechnet auf den committeten Bytes des Merge-Commits `856d35e0f9ca0cd649fef308fa7332cbde0f8b95` = PR-#20-Head `5443d849cc45a3f94f46558a4087bbf033f08288`; Git-Blob-SHA-1 als Zusatz-Locator: `41aeb90ed77b4bc03654208d378772c083791609`. Claim-Grenze: `overall_pass=True` = 9/9 Pipeline-Integritaets-Gates, KEIN finaler/thermodynamischer T_BKT-Claim; quotable nur Paar (24,32), NR-PHY042-02/03 bleiben bestehen) |
| BC811AD3299EAB2D | 2026-07-03 | results | repo-native: `results/260702 PHY041 honeycomb wang-landau entropic helicity report.txt` (korrektur: Alt-Zeile BE7B703D270732F2 matchte nie die committeten Bytes) |
| 0D6A92BA24A6C9F6 | 2026-06-04 | results | repo-native: `results/260602 PHY026 wolff report.txt` (stand: SUPERSEDED-Header vom Konventionswechsel per-Site angehaengt, PR #2; Erst-Eintrag 9DA595C33D1B870A = Drive-Stand) |
| F1CE3D7A65C576E4 | 2026-06-12 | spec | repo-native: `spec/260612 PHI HEX hks tbkt extrapolation method v01.md` (korrektur: Alt-Zeile D650EC6A5A08AADC matchte nie die committeten Bytes) |
| 14778405040BCBD9 | 2026-07-03 | spec | repo-native: `spec/260702 PHI HEX phy041 honeycomb entropic tbkt method v01.md` (korrektur: Alt-Zeile 386A9752D410E844 matchte nie die committeten Bytes) |
| 647F5F280E5492AD | 2026-07-03 | spec | repo-native: `spec/260703 PHI HEX honeycomb reference conventions audit v01.md` (korrektur: hatte keinen Eintrag; Vertragsquelle seit PR #18) |
| 902308D03FA17B47 | 2026-06-11 | src | repo-native: `src/260602 PHI HEX core v2 2 hardened.py` (stand: nach PR #6/#8 Vektorisierung + cliff_delta-Fix; Erst-Eintrag 43B2FDBAE7B5B2F2) |
| D1C76F97E2C67A0C | 2026-06-19 | src | repo-native: `src/260602 PHY026 wolff cluster v01.py` (stand: nach PR #14 portable Imports; Erst-Eintrag 52C986DD1902A28F) |
| C80D54576A5FC28C | 2026-06-19 | src | repo-native: `src/260602 PHY027 precision fss v01.py` (stand: nach PR #14 portable Imports; Erst-Eintrag C90447EDC7E22A31) |
| 3D9E7790E27DA707 | 2026-06-19 | src | repo-native: `src/260602 PHY028 square validation v01.py` (stand: nach PR #14 portable Imports; Erst-Eintrag 0AD5B381DF189D6B) |
| E1E9DBD9997770DF | 2026-06-19 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (stand: nach PR #14 portable Imports; Erst-Eintrag 01298D5B551BE783) |
| 4FF5E1D3DE186AB6 | 2026-06-13 | src | repo-native: `src/260609 PHY033 kagome tbkt per-site v01.py` (korrektur: Alt-Zeile 34E2DBB28702618D matchte nie die committeten Bytes; enthaelt REF_KAGOME_CONFIDENCE seit PR #11) |
| DDCBAD6B0836E940 | 2026-06-19 | src | repo-native: `src/260616 PHY039 fourth-order helicity modulus v01.py` (stand: nach PR #14 portable Imports; Erst-Eintraege 76E11AAF96595EA6/B5BC77D9F5166D0F) |
| 3684729AF36C781F | 2026-06-19 | src | repo-native: `src/260616 PHY040 wang-landau entropic helicity v01.py` (stand: nach PR #14 portable Imports; Erst-Eintrag 1B36F10F747DBF6B) |
| 82A4E955CC78E736 | 2026-06-07 | src | repo-native: `src/phy017 validation kernel v1 3 1.py` (stand: nach Code-Review-Haertung PR #4; Erst-Eintrag 3468FAA595DAEF59 = Drive-Stand) |
| 6B8F6E35DDB31788 | 2026-06-07 | src | repo-native: `src/phy024/PHY024_R0_XY_PhiHex_Reference_v01.py` (stand: nach Code-Review-Haertung PR #4; Erst-Eintrag E62082D9A9D52ACF = Drive-Stand) |
| A815E204DD76C194 | 2026-06-12 | tests | repo-native: `tests/conftest.py` (korrektur: hatte keinen byte-genauen Eintrag; Modul-Loader, mehrfach per PR erweitert) |
| AEC818965BC7ABA7 | 2026-06-04 | tests | repo-native: `tests/test_cross_validation_core_phy028.py` (korrektur: hatte keinen Eintrag) |
| 90B56DC0CF69CFB5 | 2026-06-19 | tests | repo-native: `tests/test_helicity_isotropy_t0.py` (korrektur: hatte keinen Eintrag; T=0-Isotropie-Orakel aus PR #15) |
| 609ABE8A37963F12 | 2026-06-07 | tests | repo-native: `tests/test_helicity_per_site.py` (korrektur: hatte keinen byte-genauen Eintrag) |
| 1B6EF3BA02106C6B | 2026-07-03 | tests | repo-native: `tests/test_honeycomb_reference_conventions.py` (korrektur: hatte keinen Eintrag; Referenzband-Gate aus PR #18) |
| 27F8F23EFB06F667 | 2026-07-03 | tests | repo-native: `tests/test_phy041_doc_drift.py` (korrektur: hatte keinen Eintrag; Doku-Drift-Gate aus PR #18) |
| 748CE6BD9D1BF99D | 2026-06-07 | tests | repo-native: `tests/test_tbkt_honeycomb.py` (stand: nach PHY032-PR #5; Erst-Eintrag 3FC5DB6EF124D21E) |
| 6F2F10E3A0E2FBDC | 2026-06-09 | tests | repo-native: `tests/test_tbkt_kagome.py` (korrektur: Alt-Zeile 401D99A49ABAB6ED matchte nie die committeten Bytes) |
| 92A54B6416809F98 | 2026-06-04 | tests | repo-native: `tests/test_tbkt_triangular.py` (korrektur: hatte keinen byte-genau passenden Eintrag) |
| 3794252FE709E961 | 2026-07-07 | tests | repo-native: `tests/test_sources_integrity.py` (NEU: SHA-First-Integritaets-Gate, erzwingt byte-genaue SOURCES.md-Deckung + PHY042-Voll-SHA-Pin; Issue #21; KEINE Drive-Quelle) |

## Referenz-Konfidenz (append-only)

| Referenz | Wert | Quelle(n) | Konfidenz | Notiz |
|---|---|---|---|---|
| T_BKT(kagome), reines XY | 0.825 | arXiv:2501.07388 (= publ. J.Phys.A 2025, doi:10.1088/1751-8121/ada988) | **SINGLE-SOURCE / mittel** | Web-Recherche 2026-06-13: KEINE unabhaengige Zweit-Berechnung des reinen XY-Kagome-T_BKT gefunden. XY-VBEG-Kagome (Physica A 2018, S0378437118303406) ist ein ANDERES Modell, nicht vergleichbar. Wert ist zudem ein selbst-deklarierter "rough estimate" (L=48..192). Plausibel via z=4 zwischen Honeycomb 0.573 und Triangular 1.418, aber nicht 2.-Quellen-gestuetzt. Code: `REF_KAGOME_CONFIDENCE` in PHY033. |
| T_BKT(honeycomb), reines XY | 0.573 | arXiv:2501.07388 + arXiv:2406.12076 | **corroborated** | Honeycomb hat eine dedizierte Zweitquelle (2406.12076, umfassende MC-Analyse) → staerker belegt als kagome. |
| T_BKT(triangular), reines XY | 1.418 | arXiv:2501.07388 | single-source | Wie kagome aus derselben Multi-Lattice-Linie; keine separate Zweitquelle erfasst. |

## Code-Audit 2026-07-10 — Nachtrag (append-only)

Audit-Fixes (spec/260710 PHI HEX code audit v01.md, CHANGELOG 2026-07-10):
P0-Geometrie-Fix square (PHY028/039/040 neu gerechnet), Pol-Guards,
Gate-/Test-Haertung. Zusaetzlich Korrektur-Zeilen fuer Altlasten, die das
gehaertete pfadgebundene Gate aufgedeckt hat (CRLF-Staging-Hashes auf
repo-native-Zeilen; ein Ziel-Feld `src` statt `src/phy024`). Alt-Zeilen
bleiben unveraendert als Lineage stehen; letzte Zeile pro Pfad gewinnt.

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 539B43CB97617CC7 | 2026-07-10 | docs/ADR | repo-native: `docs/ADR/ADR-001-repo-anlage.md` (docs neu im SOURCES-Scope; Stand nach datiertem Nachtrag 2026-07-10 (dde/CI-Korrektur)) |
| 5F29E8C186C450A9 | 2026-07-10 | results | repo-native: `results/260602 PHY028 square report.txt` (stand: SUPERSEDED-Header 2026-07-10 angehaengt (H1-Bug-Lineage); Erst-Eintrag 73C8810C093BAA73) |
| 993ECBA310F18817 | 2026-07-10 | results | repo-native: `results/260604 PHY030 triangular tbkt per-site report.txt` (korrektur (Pfad-Bindung Audit 2026-07-10): Alt-Zeile 40ACCA3C4A63EB6B war CRLF-Staging-Hash; Bytes unveraendert, jetzt committed-LF gepinnt) |
| 2D8930A6F6335064 | 2026-07-10 | results | repo-native: `results/260604 PHY030 v02 wm-logfit report.txt` (korrektur (Pfad-Bindung Audit 2026-07-10): Alt-Zeile 06D49F65483D2FEB war CRLF-Staging-Hash; Bytes unveraendert, jetzt committed-LF gepinnt) |
| 8823BB6FFE354ACF | 2026-07-10 | results | repo-native: `results/260607 PHY032 honeycomb wm-logfit bootstrap report.txt` (korrektur (Pfad-Bindung Audit 2026-07-10): Alt-Zeile FE09590499875FF7 war CRLF-Staging-Hash; Bytes unveraendert, jetzt committed-LF gepinnt) |
| 927D147E1616D088 | 2026-07-10 | results | repo-native: `results/260609 PHY033 kagome tbkt per-site report.txt` (korrektur (Pfad-Bindung Audit 2026-07-10): Alt-Zeile 804F71EFAE465181 war CRLF-Staging-Hash; Bytes unveraendert, jetzt committed-LF gepinnt) |
| 6B32E36EE2285BB2 | 2026-07-10 | results | repo-native: `results/260616 PHY039 fourth-order helicity modulus report.txt` (stand: SUPERSEDED-Header 2026-07-10 angehaengt (H1-Bug-Lineage); Erst-Eintraege 0C56953B89615AF7/99DEED878B6A5BFA) |
| 40286170CEEE5614 | 2026-07-10 | results | repo-native: `results/260616 PHY040 wang-landau entropic helicity report.txt` (stand: SUPERSEDED-Header 2026-07-10 angehaengt (H1 + 1/t-Method-Drift); Erst-Eintrag E479797E546F20F0) |
| D7A15F9064AA1D11 | 2026-07-10 | results | repo-native: `results/260710 PHY028 square report v02.txt` (NEU: Gate-Evidenz PHY028 v02 nach edge_disp-Fix, deterministisch seed=42; (16,32)=0.8841 (-1.05%), 1%-Gate ehrlich FAIL) |
| A1E9973216BFD77C | 2026-07-10 | results | repo-native: `results/260710 PHY039 fourth-order helicity modulus report v02.txt` (NEU: Gate-Evidenz PHY039 v02 nach edge_disp-Fix, seed=42; Y4-Dip ausserhalb Fenster, Dip-Gates ehrlich FAIL) |
| 2DBAEB5713701CE8 | 2026-07-10 | spec | repo-native: `spec/260710 PHI HEX code audit v01.md` (NEU: Vertragsquelle Code-Audit 2026-07-10 (H1/M1/WL-H1/WL-H2 + O1-O7)) |
| 6E7AB20C425DBA43 | 2026-07-10 | src | repo-native: `src/260602 PHY026 wolff cluster v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 94CC8445EF365838 | 2026-07-10 | src | repo-native: `src/260602 PHY028 square validation v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| F2BBD4A085460E37 | 2026-07-10 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| DE62E31D29044C82 | 2026-07-10 | src | repo-native: `src/260604 PHY030 triangular tbkt per-site v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 43697DBAE0CB16D6 | 2026-07-10 | src | repo-native: `src/260604 PHY030 triangular tbkt per-site v02 wm-logfit.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 3A2E469ABCA7484A | 2026-07-10 | src | repo-native: `src/260607 PHY031 honeycomb tbkt per-site v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| FC493341E8D87C41 | 2026-07-10 | src | repo-native: `src/260611 PHY034 honeycomb hks extrapolation v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 14042E66470DF172 | 2026-07-10 | src | repo-native: `src/260611 PHY035 honeycomb hks dense ladder v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 4DBD65AF13EBB51A | 2026-07-10 | src | repo-native: `src/260611 PHY036 honeycomb hks large ladder v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| B9C8F44697C74697 | 2026-07-10 | src | repo-native: `src/260611 PHY037 hks multilattice extrapolation v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| DF691A1A187A428E | 2026-07-10 | src | repo-native: `src/260612 PHY038 honeycomb hks highstat v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 1841A17489E6292F | 2026-07-10 | src | repo-native: `src/260616 PHY039 fourth-order helicity modulus v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| D7DF334DFAAAE2AD | 2026-07-10 | src | repo-native: `src/260616 PHY040 wang-landau entropic helicity v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 4F438C2E89F7ED5F | 2026-07-10 | src | repo-native: `src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 3773502F49499D0C | 2026-07-10 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 6B8F6E35DDB31788 | 2026-07-10 | src/phy024 | repo-native: `src/phy024/PHY024_R0_XY_PhiHex_Reference_v01.py` (korrektur (Pfad-Bindung Audit 2026-07-10): Alt-Zeile 6B8F6E35DDB31788 hatte Ziel `src` statt `src/phy024`; Bytes unveraendert) |
| 8BB6A3804D14B320 | 2026-07-10 | tests | repo-native: `tests/conftest.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 744926E0F2C63912 | 2026-07-10 | tests | repo-native: `tests/test_honeycomb_reference_conventions.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| C34BC954F4C2DA3C | 2026-07-10 | tests | repo-native: `tests/test_module_smoke_gates.py` (NEU: Import-+Orakel-Smokes phy017/PHY027/PHY029/phy024 R0+R2 (Coverage-Schliessung)) |
| 2CB8026E92BAFCA8 | 2026-07-10 | tests | repo-native: `tests/test_phy028_square_geometry.py` (NEU: H1-Uniform-Twist-/min-image-Orakel + M1-Pol-Rejektions-Gates) |
| EDC5D087A8DBD0A0 | 2026-07-10 | tests | repo-native: `tests/test_phy039_fourth_order_modulus.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| F7568BA3AEA5D162 | 2026-07-10 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 5DFCBEFC8E4FD8D5 | 2026-07-10 | tests | repo-native: `tests/test_phy042_wl_fss.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 7EA7FD38F605DFF6 | 2026-07-10 | tests | repo-native: `tests/test_sources_integrity.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| F2A2D9EF3D28489C | 2026-07-10 | tests | repo-native: `tests/test_tbkt_honeycomb.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 1A5FA8A46B0862B9 | 2026-07-10 | tests | repo-native: `tests/test_tbkt_honeycomb_bootstrap.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| ED24AF221FB962AC | 2026-07-10 | tests | repo-native: `tests/test_tbkt_kagome.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| F25FD1C09DA0784E | 2026-07-10 | tests | repo-native: `tests/test_tbkt_triangular.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| F001F2F448D80896 | 2026-07-10 | tests | repo-native: `tests/test_tbkt_wm_logfit.py` (stand: Code-Audit-Fixes/Haertung 2026-07-10 (siehe spec/260710 + CHANGELOG)) |
| 9808BD879D79CCD9 | 2026-07-10 | results | repo-native: `results/260710 PHY040 wang-landau entropic helicity report v02.txt` (NEU: Gate-Evidenz PHY040 v02 nach edge_disp-Fix + 1/t-Instrumentierung, seed=42; Paare +0.85%/+2.10%, Bias-Gate ehrlich FAIL; '1/t-Phase=NIE' live bestaetigt) |
| D5506272366D8BA0 | 2026-07-10 | spec | repo-native: `spec/260710 PHI HEX code audit v01.md` (stand: Audit-Spec um PHY039-/PHY040-Re-Run-Resultate ergaenzt; supersedet vorherige Zeile gleicher Datei) |
| 24F4DA84EB5F0C9E | 2026-07-10 | spec | repo-native: `spec/260710 PHI HEX code audit v01.md` (stand: O4-Teil-Entwarnung (PHY035-Punktschaetzer mit Guard exakt reproduziert); supersedet vorherige Zeile gleicher Datei) |
| DF0EDE8BF15A8C43 | 2026-07-10 | tests | repo-native: `tests/test_phy035_hks_dense_ladder.py` (stand: Smoke-Statistik 4/50/25 -> 6/100/40 (altes Mini-Crossing (16,32) war Pol-Artefakt, vom M1-Guard korrekt verhindert)) |
| A6E8E1A495D88165 | 2026-07-10 | spec | repo-native: `spec/260710 PHI HEX code audit v01.md` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| B10C51910AD9073E | 2026-07-10 | src | repo-native: `src/260602 PHY028 square validation v01.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| 014951A5950F9EA6 | 2026-07-10 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| 7A687DB6D11C4304 | 2026-07-10 | src | repo-native: `src/260604 PHY030 triangular tbkt per-site v01.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| 8C202FC7835E5556 | 2026-07-10 | src | repo-native: `src/260604 PHY030 triangular tbkt per-site v02 wm-logfit.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| A4D48816122EF3D0 | 2026-07-10 | src | repo-native: `src/260607 PHY031 honeycomb tbkt per-site v01.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| A67312BECDFD41FC | 2026-07-10 | src | repo-native: `src/260616 PHY040 wang-landau entropic helicity v01.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| CC63311768DAB1E8 | 2026-07-10 | tests | repo-native: `tests/test_phy028_square_geometry.py` (stand: P2-Fix 2026-07-10b (Codex-Review PR#23) - Crossing nur zwischen benachbarten Gitterpunkten, kein Interpolieren ueber Pol-Luecken; committete v02-Evidenz bit-genau reproduziert) |
| B36933622FA93E77 | 2026-08-08 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (N2-Fix 2026-08-08 (Review-Nachtrag spec/260710 §4): Docstring-Drift - zurueckgezogener V&V-Anker '+0.16%' auch im Header korrigiert) |
| F90D2729F38E2E09 | 2026-08-08 | src | repo-native: `src/260616 PHY040 wang-landau entropic helicity v01.py` (N1-Fix 2026-08-08 (Review-Nachtrag spec/260710 §4, M3-Klasse): None-Guard im BILANZ-Print (Crash vor Gate-Report ohne Paar-Crossing) + O8-Stream-Inventar-Kommentar; Sampler + Valid-Pfad-Output unveraendert) |
| BDF5D289BE2F6F43 | 2026-08-08 | spec | repo-native: `spec/260710 PHI HEX code audit v01.md` (stand: Nachtrag Review-Pass 2026-08-08 (§4: N1/N2 gefixt, O8/O9 offen, Lint-Baseline-Drift gepinnt); supersedet vorherige Zeile gleicher Datei) |
| 9E4E6909FDA65E6F | 2026-08-08 | spec | repo-native: `spec/260808 PHI HEX phy043 triangular convention-free crossing method v01.md` (NEU: Methoden-Spec PHY043 (Audit O1: konventionsfreier Quercheck triangular via Binder U4 + xi_2/L; Splay-/Crossing-Vertraege; Pilot-Power-Korrektur dokumentiert)) |
| 25DEAA53AA330F20 | 2026-08-08 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (NEU: PHY043 konventionsfreier Quercheck triangular (U4 + xi_2/L auf Wolff-Pipeline; Stream-Basis 900 mit T-Index, Audit O1/O2)) |
| 40D186525B32FB06 | 2026-08-08 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (NEU: PHY043-Gates (iid-U4-Orakel exakt 2-1/N, Moden-Buchhaltung exakt, Splay-/Crossing-Vertraege fails-closed, Mini-MC-Smoke)) |
| 5C8023B58DEE5DD0 | 2026-08-08 | results | repo-native: `results/260808 PHY043 triangular convention-free crossing report.txt` (NEU: Gate-Evidenz PHY043 Finallauf L=9/13/19/25, T=1.36..1.70, 8 Seeds/800 Messungen, seed=42, OVERALL PASS 6/6, ~688 s; Splay-Lagen 1.50..1.64, NR-PHY043-01) |
| 3DDB36EB7D36C425 | 2026-08-17 | tests | repo-native: `tests/test_sources_integrity.py` (stand: Plattform-Portabilitaets-Fix 2026-08-17 - Gate hasht Index-Bytes statt Arbeitsbaum (core.autocrlf machte 68 von 88 Dateien zu falschen Positiven unter Windows) + neue Regel 5 Arbeitsbaum-vs-Index-Drift) |

### README-Figur 2026-10-16 (repo-native, aus committetem Gate-Report)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 6C7CE0F4BC813EF4 | 2026-10-16 | docs/figures | repo-native: `docs/figures/make_readme_figure.py` (README-Figur: liest ausschliesslich den committeten PHY042-Gate-Report, kein Fit/Smoothing) |
| 5367E12B4D6596A8 | 2026-10-16 | docs/figures | repo-native: `docs/figures/phy042_helicity_honeycomb_light.png` (erzeugt von make_readme_figure.py aus results/260707 PHY042 ... gate report.json (hell)) |
| F8A6D3CEC1A11895 | 2026-10-16 | docs/figures | repo-native: `docs/figures/phy042_helicity_honeycomb_dark.png` (erzeugt von make_readme_figure.py aus results/260707 PHY042 ... gate report.json (dunkel)) |

## W4 Evidence-Contract Hardening 2026-09-27 — append-only

Issue #45: Quellenversions- und Validitaetssemantik gehaertet. Historische
Zeilen bleiben unveraendert; die folgenden repo-native SHA-256-Praefixe sind
die aktuellen Bytes auf dem W4-Haertungs-Branch.

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 400E0775C1008893 | 2026-09-27 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (Issue #45: Ein-Walker-Spread/Domaene fail-closed `null`; getrennte effektive Evidenzbasis; aktueller versionierter Honeycomb-Ledger; W4-Walker-Preflight) |
| 0A9BCB93A92C35E6 | 2026-09-27 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Issue #45: Report-Limit-Metadaten aus echtem Lauf statt Hardcode) |
| C7442E4CA5FBCD8B | 2026-09-27 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Issue #45: Referenzledger-, >=3-Walker- und fail-closed-Domaenen-Gates) |
| D2C1E1DBEE31F24F | 2026-09-27 | tests | repo-native: `tests/test_honeycomb_reference_conventions.py` (Issue #45: aktuelle Quellenfassungen statt supersedierter beta/v1-Annahmen) |
| 5C808981447254C8 | 2026-09-27 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Issue #45: dynamische Report-Metadaten gegen Drift getestet) |
| FDF312FCABD7EF24 | 2026-09-27 | spec | repo-native: `spec/260703 PHI HEX honeycomb reference conventions audit v01.md` (Quellenversions-Audit 2026-09-27; aktuelle vs supersedierte Evidenz getrennt) |
| A54242EEE218464C | 2026-09-27 | spec | repo-native: `spec/260927 PHI HEX w4 preregistration v01.md` (NEU: fail-closed W4-Praeregistrierung, Kalibrier-/Stop-/Modellwahl-Vertrag) |

### W4 Kalibrierungs-Runner + 1/t-Instrumentierung 2026-09-27

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 0F229401722FBAF9 | 2026-09-27 | src | repo-native: `src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py` (Issue #45: reale B&P-1/t-Aktivierung und Umschalt-Sweep werden im geerbten WLResult persistiert; vorher Default-False/0 trotz aktivem 1/t) |
| 6C41C8B52BFC3161 | 2026-09-27 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (Regression fuer 1/t-Metadaten + Slow-Smoke bindet Aktivierung an echten Lauf) |
| E2F5DEB4948F0A7E | 2026-09-27 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (NEU: vorregistrierter L64-Kalibrierungsrunner; 2 WL-Walker + Wolff-Quercheck; Kosten/Konvergenz/Coverage; kein T_BKT-Claim) |
| 81332F7043BE1C20 | 2026-09-27 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (NEU: Stream-, Budget-, Input- und Stopregel-Gates fuer PHY044) |
| FA91A37669C7A8ED | 2026-09-27 | spec | repo-native: `spec/260927 PHI HEX w4 preregistration v01.md` (Stand nach 1/t- und Sampler-Effizienz-Haertung; supersedet vorherige Zeile derselben Spec) |

### W4 Review-Haertung nach PR-Review 2026-09-27

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| BA08B0AC7CACC701 | 2026-09-27 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PR #51 Review: PHY032-Fallback bindet jetzt T_min UND T_max; W4-min_walkers kann nicht unter 3 abgesenkt werden) |
| E4BF196D15705FDA | 2026-09-27 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression fuer untere Fallback-Domaenengrenze und unveraenderliches >=3-Walker-Produktionsgate) |
| 3A40254686382E91 | 2026-09-27 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (PR #51 Review: 1%-Power-Aussage nur fuer fixierten 4-Seed/L19-Pilot; sonst UNASSESSED) |
| A7328EB31C3E2707 | 2026-09-27 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression gegen Power-Claim-Generalisation) |
| 0031239209534AF4 | 2026-09-27 | spec | repo-native: `spec/260808 PHI HEX phy043 triangular convention-free crossing method v01.md` (Power-Vertrag auf Pilotbudget begrenzt; andere Budgets brauchen eigene Analyse) |
| 6F15FC77555D3A72 | 2026-10-08 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (Stand f1c3ced: Kalibrier-Skalensignal von Produktionsgueltigkeit getrennt; Zeile nachgetragen, CI-Befund PR #51) |
| B40EBE94734FEA47 | 2026-10-08 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (Slow-Smoke: 1/t-Metadaten muessen den Lauf beschreiben; bei lnf_final=2e-4 greift 1/t nicht, engaged=False ist korrekt -- vorher Regression nur im slow-Lauf) |

### PR #51 Codex-Runde 2026-10-16 (Kopf 2b13306)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| D62FEC9729262601 | 2026-10-16 | src | repo-native: `src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py` (PR #51 Codex 2026-10-16: one_over_t_engaged erst nach mindestens einem ausgefuehrten 1/t-Sweep) |
| 4C2252A22F2D7CD1 | 2026-10-16 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (Regression: Schleifenende am Umschalter ist kein Engagement; Smoke verlangt sweeps_at_1t < wl_sweeps) |
| 191352A3084BB58C | 2026-10-16 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PR #51 Codex 2026-10-16: L=24-Fallback nur bei vollstaendigem PHY032-Gitter (grid_ok)) |
| EF693C4E7FD35AEE | 2026-10-16 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression: Teilgitter installiert keine Fallback-Domaene) |
| 6ABB9D3DD09E0ED4 | 2026-10-16 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (PR #51 Codex 2026-10-16: Pilot-Power-Aussage nur bei vollem Spec-§4-Pilotbudget (L 9/13/19, T<=1.58, n_measure=400, n_seeds=4)) |
| F246426E3F54BC46 | 2026-10-16 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression: radii=(2,9)/n_measure=1/n_seeds=4 ist nicht der Pilot) |
| 955544E84575E048 | 2026-10-16 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (PR #51 Codex 2026-10-16: Spec-§7-Provenienz (Commit, Versionen, lnf_final, Stream-IDs) im Report; wolff_n_seeds>=2 vor dem Lauf) |
| 3E49E1799F7EA082 | 2026-10-16 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression: 1 Wolff-Seed wird vor dem Lauf abgewiesen; Provenienz an Sampler-Konstanten gebunden) |

### PR #51 NaN-Gate PHY044 2026-10-17 (007acc2 R7)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| A590AA9E3D2AFA0E | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (007acc2 R7: Kalibrier-Gate an wahre Vergleiche gebunden, NaN faellt geschlossen; np.max statt max()) |
| B60BBAC5973AFE5A | 2026-10-17 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression: NaN in leak/uncovered/spread ergibt nie PASS) |

### PR #51 Wolff-Budget-Gate PHY044 2026-10-17 (Codex)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| C5FA247C144F72CD | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (PR #51 Codex 2026-10-17: leeres/ungueltiges Wolff-Messbudget vor dem Lauf abgewiesen) |
| FC4C9C28C1786D2A | 2026-10-17 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression: wolff_n_measure <= 0, nicht ganzzahlig, bool und wolff_n_burn < 0 abgewiesen) |

### PR #51 Codex-Runde 2026-10-17 (Kopf add66c1)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| D6AEFDE557B1A262 | 2026-10-17 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PR #51 Codex: Paar-Quotierbarkeit verlangt beide Coverage-Gates) |
| 6DE898DB6E6C7F2A | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (PR #51 Codex: Seeds ganzzahlig >=2; Skalenfreigabe nur aus dem L=64-Vertragslauf) |
| 9B7D11BD4FA5F7FE | 2026-10-17 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression _pair_quotable mit Leck-/Restmassen-Gate) |
| 868E97A857818F99 | 2026-10-17 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression Seeds-Typpruefung und _scale_decision) |

### PR #51 Codex-Runde 2026-10-17 (Kopf ddaaeb7)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| FF3A7798C8D29D75 | 2026-10-17 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PR #51 Codex: _pair_reason nennt das verfehlte Gate, NR-PHY042-02 nur fuer Domaenen-Faelle) |
| C50E233C69205D4E | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (PR #51 Codex: L und WL-Walker ganzzahlig vor dem Lauf) |
| 2EEE7BC293C01B44 | 2026-10-17 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression _pair_reason) |
| 61124CA1A06DDCEC | 2026-10-17 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression ganzzahlige L/Walker) |

### PR #51 Codex-Runde 2026-10-17 (Kopf d83c61e)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| CC310B3F4C55C6E3 | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (PR #51 Codex: Skalenentscheid nach bestandener Kalibrierung UNBEWERTET bis Wolff-/Kostenpruefung) |
| 955028056A596D2D | 2026-10-17 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression _scale_decision UNASSESSED) |

### PR #51 Codex-Runde 2026-10-17 (Kopf f4169d2)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| C78F8BF0F6653FB9 | 2026-10-17 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (NR-PHY043-01 nur beim bewerteten Pilot-Budget, sonst UNBEWERTET) |
| C5A754BCFED90232 | 2026-10-17 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression _no_splay_finding) |

### PR #51 Codex-Runde 2026-10-17 (Kopf 9bb54da)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 080458CC9AB9ABE9 | 2026-10-17 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Pilot-Budget verlangt das vollstaendige vorregistrierte T-Gitter 1.36..1.58) |
| DD6F4C85607F04C2 | 2026-10-17 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression verkuerzte Gitter sind kein Pilot) |

### PR #51 Codex-Runde 2026-10-17 (Kopf 2407642)

| SHA256 (16) | mtime | Ziel | Quelle |
|---|---|---|---|
| 0B33D08E2E4F8B28 | 2026-10-17 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (W4-Walker-Preflight nur ganzzahlig) |
| F84E07F7EDCA026F | 2026-10-17 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Pilot-Abgleich inkl. n_burn=300) |
| 378728494242449F | 2026-10-17 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (Provenienz vor dem Lauf erfasst) |
| 0716152C48C788F3 | 2026-10-17 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression nicht-ganzzahlige Walker) |
| D56E2C85959D1197 | 2026-10-17 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression Burn-in im Pilot-Abgleich) |
| 268A10C2FD8D573E | 2026-10-19 | docs/figures | repo-native: `docs/figures/make_readme_figure.py` (Einzel-Walker-L ohne Spread-Domaene (W4-Erratum), PR #51 Codex) |
| 886346BCF51C92BE | 2026-10-19 | docs/figures | repo-native: `docs/figures/phy042_helicity_honeycomb_dark.png` (regeneriert: L24 vollstaendig blass, Spread nicht gemessen) |
| 82664438A15F1C7A | 2026-10-19 | docs/figures | repo-native: `docs/figures/phy042_helicity_honeycomb_light.png` (regeneriert: L24 vollstaendig blass, Spread nicht gemessen) |
| 00B48D680D7A3829 | 2026-10-19 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Pilot-Gitter in aufsteigender Reihenfolge, nicht nur als Menge) |
| 5DD99D1DD22E1503 | 2026-10-19 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression umsortierte Gitter sind kein Pilot) |
| 6D33A11F543661D5 | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PHY032-Fallback verlangt 8 behaltene L24-Zeilen nach Fensterfilter) |
| EFB6AB880DA616DB | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression Teilgitter nach Fensterfilter) |
| B3294753B9113B3A | 2026-10-19 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Pilot-Gitterfolge L geordnet, nicht sortiert) |
| 8866931066A78F1D | 2026-10-19 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (fehlende Git-Provenienz bricht vor dem Sampling ab (Spec 7)) |
| A373297F696082B7 | 2026-10-19 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression umsortierte L-Folge ist kein Pilot) |
| F58897296E68C5AF | 2026-10-19 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression Lauf ohne Git-Provenienz startet nicht) |
| 16C5ED46EDFBB6B2 | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (PHY032-Fallback verlangt das exakte Vertragsgitter 0.56..0.6475) |
| 29472732674F3D91 | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression Dublette/Umsortierung im PHY032-Gitter) |
| 00334430A962BCCA | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (W4-G2(4): Crossing nur mit beiden Klammerpunkten in der gemeinsamen Domaene) |
| 0DD1D7D122E4233A | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression Klammerpunkt ausserhalb der Domaene) |
| A2D2D36A6E40B913 | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (NaN-Spread beendet die Validitaets-Domaene (fail-closed)) |
| CFA0C034183E5C2B | 2026-10-19 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (NaN fail-closed in xi, Splay-Tail und Tief-T-Merge) |
| 1DCB2EB4765C44CA | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression NaN-Spread) |
| DA0DAB2E0AB1569A | 2026-10-19 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression NaN in xi/Splay/Merge) |
| D02F79B00F7FCBE3 | 2026-10-19 | src | repo-native: `src/260927 PHY044 honeycomb w4 calibration v01.py` (unsauberer Arbeitsbaum startet keine Kalibrierung) |
| 88169459761BB954 | 2026-10-19 | tests | repo-native: `tests/test_phy044_w4_calibration.py` (Regression unsauberer Baum) |
| 58556F9474543B4E | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (Coverage je Paar ueber die gemeinsame Domaene) |
| 2C29C843D5CD9F44 | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression Paar-Coverage) |
| 93FF26B6E304A3CD | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (fehlende gemeinsame Domaene ist OUTSIDE_DOMAIN, nicht Coverage-Fehler) |
| 99F61C1304807981 | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression None-Abdeckung) |
| 106BAF09944E5CB9 | 2026-10-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (globale Gates NaN-fest (_max_fail_closed); Claim-Pfad als _assess_pair) |
| 53554F0B0659B2ED | 2026-10-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression NaN-Max und Verdrahtung des Claim-Pfads) |
| FB80B468ACC14B96 | 2026-10-19 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression SEM=inf im Tief-T-Merge) |
| 8FFB0AEE4D61C7B4 | 2026-10-21 | src | repo-native: `src/260702 PHY041 honeycomb wang-landau entropic helicity v01.py` (Issue #62: Leak-/Coverage-Gate und Drift-Maximum NaN-fest (_max_fail_closed, _coverage_gate)) |
| 408BEC74BB932218 | 2026-10-21 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (Issue #62: _max_fail_closed aus dem PHY041-Kernel re-exportiert, kein Duplikat) |
| 28A9054910232A46 | 2026-10-21 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (Regression Issue #62: NaN-Metrik -> Gate FAIL, Negativ-Kontrolle, Grenzwert, Drift-Resync) |
| 52DA21EC4A1699E8 | 2026-10-21 | tests | repo-native: `tests/test_phy041_honeycomb_wl.py` (Issue #62: + statische Verdrahtungs-Pruefung der beiden Gate-Zeilen in run_phy041) |
| 54C73629E8BFC4C7 | 2026-10-21 | src | repo-native: `src/phy017 validation kernel v1 3 1.py` (Issue #62: PASS_LINK_IDENTITY NaN-fest (modul-lokales _max_fail_closed statt builtin max)) |
| C9331907B6CABF36 | 2026-10-21 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (Issue #62: PASS_BRACKETS_REFERENCE NaN-/inf-fest (_brackets_reference)) |
| 25AC8FA552732DBF | 2026-10-21 | tests | repo-native: `tests/test_nan_minmax_phy017_phy029.py` (Regression Issue #62: NaN an Position 0/1/letzte, inf, Negativkontrolle, Grenze) |
| 5D27F71C58013559 | 2026-10-21 | src | repo-native: `src/260602 PHY029 triangular sandvik v01.py` (Issue #62: PASS_ALL_WITHIN_2PCT bei leerem valid nicht mehr vakuum-wahr) |
| 6BAD593C95EB72A2 | 2026-10-21 | tests | repo-native: `tests/test_nan_minmax_phy017_phy029.py` (+ Regression leeres valid ist kein 2%-PASS) |
| 8E70188767A60407 | 2026-11-17 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (Issue #63: _common_domain NaN-fest (K-1), _global_leak_max/_global_uncovered_max (F-1) und _assess_pairs (F-4) als reine Funktionen, _pair_quotable entfernt (K-3); verhaltensgleich fuer endliche Eingaben) |
| 08D54104009B9B67 | 2026-11-17 | src | repo-native: `src/260808 PHY043 triangular convention-free crossing v01.py` (Issue #63 K-2: _is_pilot_budget verlangt echte Ganzzahlen statt int()-Abschneiden) |
| CAF270291C22C80F | 2026-11-17 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Regression Issue #63: F-1 globale Aggregation NaN-fest, F-2/F-3 Produktions-Metriken auf echtem WLResult, F-4 Paar-Tabelle, K-1 Domaenengrenzen; 13/13 Mutanten rot) |
| 461DAC1F7F3E2E41 | 2026-11-17 | tests | repo-native: `tests/test_phy043_convention_crossing.py` (Regression Issue #63 K-2: Pilot-Budget nur mit exakten Ganzzahlen) |
| F57F704FB8D01809 | 2026-09-26 | results | repo-native: `results/260926 PHY044 honeycomb wl calibration report.json` (NEU: Gate-Log PHY044 (OVERALL PASS 7/7, seed=42, BLAS 1 Thread, numba 0.67.0/numpy 2.5.3): VAL-BIT PHY042 7/7, Speedup 5.6x bit-identisch, K1 ~L^3.3, K2 T_max 0.575/0.630/0.610/0.615, K3 prod4x -> T_req (W4-GO ohne Marge), NR-PHY044-01/-02; blind) |
| 22D650FAD5D982AD | 2026-09-26 | results | repo-native: `results/260926 PHY044 honeycomb wl calibration report.txt` (NEU: Text-Gate-Log PHY044 (inhaltsgleich zum JSON)) |
| F5F2A18A69AA228A | 2026-09-26 | results | repo-native: `results/260926 PHY045 helicity normalization O1 report.json` (NEU: Gate-Log PHY045 (OVERALL PASS, Entscheid per_area; Teil C blind)) |
| 0FFE11B90C32396B | 2026-09-26 | results | repo-native: `results/260926 PHY045 helicity normalization O1 report.txt` (NEU: Text-Gate-Log PHY045 (inhaltsgleich zum JSON)) |
| F513B3445850F3B3 | 2026-09-26 | results | repo-native: `results/260926 PHY046 honeycomb w4 wolff area-helicity report.json` (NEU: W4-v02-Gate-Log (vorregistriert; Wolff, Upsilon pro Flaeche, L=32..256, 8 Seeds): Paare 0.5649..0.5663, T_W4=0.5649, sigma_tot=0.0040, CONSISTENT (Regel C); per-Site-Quercheck 0.5713; Rohdaten je Seed) |
| A34821E0F912ED20 | 2026-09-26 | results | repo-native: `results/260926 PHY046 honeycomb w4 wolff area-helicity report.txt` (NEU: Text-Gate-Log W4 v02) |
| 41149CA07A6ADD03 | 2026-09-26 | results | repo-native: `results/260926 PHY047 per-area reanalysis committed report.json` (NEU: PHY047-Report (per Site reproduziert Originale; pro Flaeche alle Gitter leicht unter normierungsfreien Referenzen)) |
| AB7B37037D1DA13C | 2026-09-26 | results | repo-native: `results/260926 PHY047 per-area reanalysis committed report.txt` (NEU: Text-Report PHY047) |
| 6B73D8D63F2D31A3 | 2026-09-26 | results | repo-native: `results/260926 PHY048 square pipeline validation report.json` (NEU: PHY048-Report (post-hoc): Paare <= 0.5% bei 0.893; HKS-3-Parameter rauschverstaerkend (+0.45%, sigma 0.009)) |
| 87DC36DF3125E000 | 2026-09-26 | results | repo-native: `results/260926 PHY048 square pipeline validation report.txt` (NEU: Text-Report PHY048) |
| B6535B4B41CB80E5 | 2026-09-26 | spec | repo-native: `spec/260926 PHI HEX O1 helicity normalization decision v01.md` (NEU: Audit O1 entschieden - NK-Kriterium mit Upsilon pro Flaeche; Befund S2 (2026-06-04) falsifiziert) |
| FB0B85077746E66C | 2026-09-26 | spec | repo-native: `spec/260926 PHI HEX PR50 self-review v01.md` (NEU: Selbstpruefung PR #50 (validiert / falsifiziert F1-F10 / Konsequenzen)) |
| 1D5091F3337206F7 | 2026-09-26 | spec | repo-native: `spec/260926 PHI HEX w4 honeycomb preregistration v01.md` (NEU: W4-Vorregistrierung honeycomb (Band [0.560,0.580], >=3 Walker je L, T_req=0.62, Stop-Regeln S0-S2, sigma-Budget mit FSS-Floor 0.003, blindes Kalibrier-Protokoll PHY044) - committet VOR den K1-K3-Laeufen) |
| 7AFD285E25E065E5 | 2026-09-26 | spec | repo-native: `spec/260926 PHI HEX w4 honeycomb preregistration v02.md` (NEU: W4 v02 VOR jeder W4-Datennahme (Upsilon pro Flaeche, Wolff, Leiter 32..256, HKS + Varianten, Jackknife 8 Seeds; Band/Regeln unveraendert)) |
| A09710D47653D802 | 2026-09-26 | src | repo-native: `src/260926 PHY044 honeycomb wl calibration v01.py` (NEU: W4-Kalibrierung blind (K1 Kosten, K2 Praezision, K3 Hebel) + bit-identischer Numba-Zwilling des PHY041-WL-Kernels (Python-Fallback), W4_*-Konstanten + w4_verdict, BLAS-Pin vor numpy-Import) |
| 5CE136FAFD91C73F | 2026-09-26 | src | repo-native: `src/260926 PHY045 helicity normalization O1 test v01.py` (NEU: O1-Nachweis (A exakt harmonisch, B Wolff-MC eta vs Upsilon, C blinde Wolff-Effizienz) + Numba-Wolff-Kernel + Report) |
| 0BE1C991AD2CB19C | 2026-09-26 | src | repo-native: `src/260926 PHY046 honeycomb w4 wolff area-helicity v01.py` (NEU: W4-v02-Produktion + vorregistrierte Auswertung (HKS, Varianten v1-v4, Jackknife, w4_verdict)) |
| 849AA2379D254194 | 2026-09-26 | src | repo-native: `src/260926 PHY047 per-area reanalysis committed v01.py` (NEU: Neuauswertung committeter Daten pro Flaeche (PHY042/032/033/030v02), nach v02-Commit 82e2738) |
| ED913808D3A94A24 | 2026-09-26 | src | repo-native: `src/260926 PHY048 square pipeline validation v01.py` (NEU: POST-HOC V&V der W4-v02-Pipeline auf square (gleiche Leiter/Statistik)) |
| 30C0970E5DF56EAA | 2026-09-26 | tests | repo-native: `tests/test_phy044_wl_calibration.py` (NEU: VAL-BIT-S (Python-Fallback + Numba == PHY041 bit-genau), Negativ-Kontrolle Bitflip, Treiber-/Stream-Vertraege, Blind-Vertrag, Potenzgesetz-Orakel, W4-Spec-Bindung, w4_verdict-Orakel, Report-Pfad, In-Domaene-Coverage-Gate, committeter Report blind + PASS) |
| CC7630178B88B838 | 2026-09-26 | tests | repo-native: `tests/test_phy045_normalization.py` (NEU: Geometrie, Teil-A-Exaktgate (per Flaeche), T->0-Orakel Numba-Wolff, eta-Fit-Orakel, Entscheid-Logik, committeter Report) |
| 576889F9831734A9 | 2026-09-26 | tests | repo-native: `tests/test_phy046_w4_v02.py` (NEU: Spec-v02-Bindung, Seed-Vertrag, HKS-/WM-Orakel, Stop-Regel S1, exakte WM-Rekonstruktion, Mini-Produktion) |
| 611BDD28FCB0F757 | 2026-09-26 | tests | repo-native: `tests/test_phy047_reanalysis.py` (NEU: Drift-Guard (per-Site-Spalte = Originale), reine Umskalierung, Vorzeichen-Vorhersage O1, Report-Regeneration) |
| C5EBD3BB8506F64C | 2026-09-26 | tests | repo-native: `tests/test_phy048_square_validation.py` (NEU: gleiche Leiter/Statistik wie W4; committeter Report post_hoc + Paare <= 0.5%) |
| 0DA6E65CBC7726C4 | 2026-09-28 | results | repo-native: `results/260928 PHY050 deterministic G4 gate.json` (NEU: deterministischer PHY050-G4-Gate-Log von CI #196 auf Source-Head a069c702; Estimator-Mechanik PASS, Physikinterpretation explizit false) |
| B3F90443DB3C455C | 2026-09-28 | spec | repo-native: `spec/260927 PHI HEX w4 honeycomb preregistration v03 correlation-ratio.md` (stand: pre-data Runtime-/Source-Provenienz-Gate bindet Campaign und Adjudikation an exakte Softwarestaende; supersediert vorherige Zeile fuer diesen Pfad) |
| A25A81D02D633B33 | 2026-09-28 | spec | repo-native: `spec/260927 PHI HEX w4 v03a fss estimator hardening.md` (stand: v03a G0/Resume um computational provenance erweitert; supersediert vorherige Zeile fuer diesen Pfad) |
| AA98BBCF712B4BF1 | 2026-09-28 | src | repo-native: `src/260927 PHY049 honeycomb correlation ratio v01.py` (stand: Runtime-/Source-Provenienzfingerprint, strict Resume-Bindung, finite Campaign-Inputs und physikalische Row-Bounds; supersediert vorherige Zeile fuer diesen Pfad) |
| 8BC4E2B6A6E95265 | 2026-09-28 | src | repo-native: `src/260927 PHY050 correlation ratio fss recovery v01.py` (stand: G0 validiert Runtime-Provenienz und SHA-256 gegen den aktuell adjudizierenden Checkout; supersediert vorherige Zeile fuer diesen Pfad) |
| 852AB61D077BEE09 | 2026-09-28 | tests | repo-native: `tests/test_phy049_correlation_ratio.py` (stand: adversariale Provenienzdrift-, unphysikalische Row- und nonfinite/coercion Campaign-Tests; supersediert vorherige Zeile fuer diesen Pfad) |
| 0B6282E86E53462A | 2026-11-19 | tests | repo-native: `tests/test_phy050_correlation_fss.py` (Supersession #50/#52/#54: byte-identisch aus #52 c92d322; dort fehlte die SOURCES-Zeile (CI-Rot #52); Praefix aus dem Blob nachgerechnet) |
| A3B56B50B4A0F223 | 2026-09-27 | spec | repo-native: `spec/260926 PHI HEX honeycomb reference provenance addendum v01.md` (stand: Nachtrag 4; de Andrade v4 Honeycomb-Faktor 4/(3 sqrt(3)) + NK-Kriterium primaertextlich verifiziert; beta-Werte versionsspezifische Lineage; supersedet vorherige Zeile) |
| F0E6E9A03B23F7F5 | 2026-09-27 | results | repo-native: `results/260926 PHY046 W4 v02 interpretation note.md` (stand: de-Andrade-Normierung primaertextlich geschlossen; W4-v03a/PHY050 G4 implementiert, Claim-Decke bleibt G0/G5/G6; supersedet vorherige Zeile) |
| 341E4796FCA3ABF2 | 2026-09-29 | results | repo-native: `results/260928 PHY051 kagome area-helicity report.json` (NEU: Gate-Evidenz PHY051 kagome, Leiter 32..192, 17 T-Punkte, 8 Seeds, Seed-Basis 51M+1M, 3.0 CPU-h, Lauf 2026-09-29 14:41-15:26 UTC; OVERALL PASS 6/6; pro Flaeche T_P=0.8155 CONSISTENT, per Site 0.8318 S2 (NR-PHY051-01); Rohdaten beider Kanaele enthalten) |
| 1B253B0DBC1B86FB | 2026-09-29 | results | repo-native: `results/260928 PHY051 kagome area-helicity report.txt` (NEU: Text-Report PHY051 kagome) |
| 41D9106ECE487908 | 2026-09-29 | results | repo-native: `results/260928 PHY051 triangular area-helicity report.json` (stand: mit Zeitstempel-Feldern regeneriert (run_utc=None, Lauf 2026-09-28 18:59-19:58 UTC laut Commit 92de34d); Rohdaten byte-identisch; supersediert vorherige Zeile fuer diesen Pfad) |
| 191672A38CE2D3AC | 2026-09-29 | results | repo-native: `results/260928 PHY051 triangular area-helicity report.txt` (stand: Text-Report regeneriert; supersediert vorherige Zeile fuer diesen Pfad) |
| 08F99CD281D1DCC0 | 2026-09-28 | spec | repo-native: `spec/260928 PHI HEX cross-family review PR50-52 v01.md` (stand: +Befund py3.14-forkserver/Windows-spawn fuer PHY045/046-Pools (nicht blockierend, Fix wie PHY051) + Squash-Rebase-Hinweis fuer #52/#54; supersediert vorherige Zeile fuer diesen Pfad) |
| FA047DBD8DB51C71 | 2026-09-28 | spec | repo-native: `spec/260928 PHI HEX phy051 triangular kagome per-area preregistration v01.md` (stand: Nachtrag v01a VOR Sicht der Daten - v2 = groesstes Paar allein, S1/S1b-Reihenfolge, Diagnostik sigma_FSS ohne v3 (nicht entscheidend), regenerate-CLI; Regeln/Baender/Wahrheitstafel unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 7E62CA83C297098A | 2026-09-29 | src | repo-native: `src/260928 PHY051 triangular kagome area-helicity crosscheck v01.py` (stand: Lauf-Zeitstempel run_utc_start/end in Produktion + Report (Reality-Anchor; Altlaeufe None); keine Protokoll-Aenderung; supersediert vorherige Zeile fuer diesen Pfad) |
| 9932667169B47727 | 2026-09-29 | tests | repo-native: `tests/test_phy051_area_crosscheck.py` (stand: Zeitstempel-Gate in der Mini-Produktion; supersediert vorherige Zeile fuer diesen Pfad) |
| 72FD336FAEDD5946 | 2026-11-19 | src | repo-native: `src/260706 PHY042 honeycomb wl fss v01.py` (Supersession #50/#52/#54: additiver Legacy-Block fuer PHY044-WL (PHY042_REPORT_V01, DOMAIN_THRESHOLD, _UNMEASURED_REASON, _walker_domain, _domain_status; Wortlaut #50 21b51d1), ohne _pair_domain_limit; NaN-Spread fail-closed ueber main-_validity_domain) |
| 00665B407A689F3A | 2026-11-19 | tests | repo-native: `tests/test_phy042_wl_fss.py` (Legacy-API: NaN-Spread -> Domaene endet/leer (Negativtest, 3 Positionen), Positivkontrolle endlicher Spread, Schwellenrand, Ein-Walker, kein _pair_domain_limit) |
| 634C94F4E8CFBA70 | 2026-11-19 | tests | repo-native: `tests/test_phy044_wl_calibration.py` (Supersession: Band B gegen die Herleitung der #50-Prereg v01 statt live REF_BAND["nn_mc"]; neuer Test: B stammt nicht aus REF_PRIMARY_KEYS/REF_BAND, main-Prereg 260927 v01 verbietet Min/Max-Band, beide B-Kanaele im Ledger superseded) |
| 41D9106ECE487908 | 2026-11-19 | results | repo-native: `results/260928 PHY051 triangular area-helicity report.json` (KORREKTUR zur Zeile 41D9106ECE487908 vom 2026-09-29, Codex #54 P2 SOURCES:277: das dort genannte Lauf-Intervall "2026-09-28 18:59-19:58 UTC" ist NICHT gemessen - der Report fuehrt run_utc_start/run_utc_end = null. Belegt sind nur die Schranken Prereg-Commit 994fdf9 (2026-09-28 18:59:33 UTC) und Daten-Commit 92de34d (20:01:56 UTC) sowie wall_s = 3533.8 aus dem Report; Bytes unveraendert) |
| 397AFD1562532965 | 2026-11-19 | src | repo-native: `src/260928 PHY051 triangular kagome area-helicity crosscheck v01.py` (Codex #54 eingebaut: PASS_INPUT_COMPLETE gegen PHY051_PLAN (_input_matches_plan), O1-Label nur bei overall_pass is True (gated_o1_label), Jackknife-SE fail-closed bei fehlendem/nicht-endlichem Replikat, BLAS-Threads erzwungen statt setdefault; committete Reports regenerieren unveraendert) |
| 4925FBCC59420C75 | 2026-11-19 | tests | repo-native: `tests/test_phy051_area_crosscheck.py` (Codex #54: Vollvergleich regenerierter Report (JSON rel 1e-9 + Text) mit Positivkontrolle, Plan-Abweichungen (13 Mutanten) + Positivkontrolle, gegatetes O1-Label inkl. Verdrahtung, Jackknife None/NaN/inf, BLAS-Quelltextpruefung; Synthetik-Tests pruefen die Wahrheitstafel auf Kanal-Ebene) |
| DFC1888B531F87B2 | 2026-11-19 | spec | repo-native: `spec/260703 PHI HEX honeycomb reference conventions audit v01.md` (Supersession #50/#52/#54: nur neuer Nachtrag 2026-11-19 - Normierungs-Provenienz 4/(3 sqrt(3)) der Helicity-Kanaele aus dem #52-Addendum; Ledger-Werte unveraendert; entscheidet O1 nicht) |
| F50684A1B6682673 | 2026-11-21 | src | repo-native: `src/260926 PHY044 honeycomb wl calibration v01.py` (Codex #75 P1: BLAS-Pin erzwungen (`os.environ[...] = "1"`) statt setdefault; sonst unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 572FA4BC476DB44D | 2026-11-21 | src | repo-native: `src/260926 PHY045 helicity normalization O1 test v01.py` (Codex #75 P1: BLAS-Pin erzwungen; VAL-BIT `backend_bit_identity` + `production_run_backend` (Numba nur nach bitgleichem Voll-Kernel-Vergleich, je Interpreter gecacht, bei Fehlschlag Abbruch); mc_point und wolff_efficiency_point daran gebunden; keine Aenderung am Kernel selbst; supersediert vorherige Zeile fuer diesen Pfad) |
| 329C53FB1B565E95 | 2026-11-21 | src | repo-native: `src/260926 PHY046 honeycomb w4 wolff area-helicity v01.py` (Codex #75 P1/P2: BLAS-Pin erzwungen; _job ueber production_run_backend; _jk_se fail-closed; produce in L-Bloecken mit Budget-Stop S0 (unmeasured_L); analyse gibt bei unvollstaendiger Leiter Regel S0; v2/v3 an registrierte Paare gebunden; committeter Report regeneriert unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 9BC12A92CE2C1437 | 2026-11-21 | src | repo-native: `src/260926 PHY048 square pipeline validation v01.py` (Codex #75 P1: BLAS-Pin erzwungen; _job ueber production_run_backend; supersediert vorherige Zeile fuer diesen Pfad) |
| 652CBEED359A53EA | 2026-11-21 | src | repo-native: `src/260927 PHY049 honeycomb correlation ratio v01.py` (Codex #75 P2: PHY031 (honeycomb-Builder) in _RUNTIME_SOURCE_PATHS; supersediert vorherige Zeile fuer diesen Pfad) |
| DA63A7EB13AA6161 | 2026-11-21 | src | repo-native: `src/260927 PHY050 correlation ratio fss recovery v01.py` (Codex #75 P2: PHY031 in _RUNTIME_SOURCE_PATHS (identisch zu PHY049); supersediert vorherige Zeile fuer diesen Pfad) |
| 5A050C656BDAA396 | 2026-11-21 | src | repo-native: `src/260928 PHY051 triangular kagome area-helicity crosscheck v01.py` (Codex #75 P1: _job ueber PHY045.production_run_backend (VAL-BIT); committete Reports regenerieren unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 44D40EEA115E7453 | 2026-11-21 | tests | repo-native: `tests/test_codex75_review_findings.py` (Regression der 6 Codex-Befunde am PR #75: BLAS-Pin (AST + frischer Prozess), VAL-BIT inkl. Vergleicher-Positivkontrolle und aller Messpfade, Jackknife, S0, v2/v3, Fingerprint; Regeneration der committeten PHY046-/PHY048-Reports; 24/24 Guard-Mutanten rot) |
| 91D52C7F8208240E | 2026-11-21 | src | repo-native: `src/260926 PHY044 honeycomb wl calibration v01.py` (Selbstpruefung S-1: _run_jobs mit explizitem fork-Kontext (sonst Standard-Kontext nur als __main__, sonst sequenziell); supersediert vorherige Zeile fuer diesen Pfad) |
| 1B3704CD8805D323 | 2026-11-21 | src | repo-native: `src/260926 PHY045 helicity normalization O1 test v01.py` (Selbstpruefung S-1/S-2/S-3: job_pool/map_jobs (Start-Methoden-unabhaengiger Pool), VAL-BIT stellt den globalen numpy-RNG wieder her, production_backend_name; part_b/part_c ueber map_jobs; supersediert vorherige Zeile fuer diesen Pfad) |
| 7C0161031C1FCA51 | 2026-11-21 | src | repo-native: `src/260926 PHY046 honeycomb w4 wolff area-helicity v01.py` (Selbstpruefung S-1/S-3: Pool ueber PHY045.job_pool, VAL-BIT vor dem ersten Job, Feld backend in Produkt und Report (Altlauf None); committeter Report regeneriert unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| BD826652795FC01A | 2026-11-21 | src | repo-native: `src/260926 PHY048 square pipeline validation v01.py` (Selbstpruefung S-1: produce ueber PHY045.map_jobs; supersediert vorherige Zeile fuer diesen Pfad) |
| DEB1C6C62A077D56 | 2026-11-21 | src | repo-native: `src/260927 PHY049 honeycomb correlation ratio v01.py` (Selbstpruefung S-1: Block-Produktion ueber PHY045.map_jobs; supersediert vorherige Zeile fuer diesen Pfad) |
| EA730A5B9BD09375 | 2026-11-21 | tests | repo-native: `tests/test_codex75_review_findings.py` (+ Selbstpruefung: Pool unter erzwungenem forkserver parallel == sequenziell (PHY044-WL/045/046/048/049), job_pool-Zweige, RNG-Neutralitaet des VAL-BIT, backend-Feld; 75 Tests, 32/32 Guard-Mutanten rot; supersediert vorherige Zeile fuer diesen Pfad) |
| 8060D067CA9E210A | 2026-11-21 | src | repo-native: `src/260926 PHY044 honeycomb wl calibration v01.py` (Review-Runde 3: fork nur unter Linux (macOS nicht fork-sicher), Pin-Kommentar fuer fork-Worker korrigiert; supersediert vorherige Zeile fuer diesen Pfad) |
| 60CBD48FF10138B1 | 2026-11-21 | src | repo-native: `src/260926 PHY045 helicity normalization O1 test v01.py` (Review-Runde 3: _fork_is_safe (fork nur unter Linux), Docstrings zu fork-Workern (erben Pin und VAL-BIT-Cache) korrigiert; supersediert vorherige Zeile fuer diesen Pfad) |
| 9B7F11BE430DFE13 | 2026-11-21 | src | repo-native: `src/260926 PHY046 honeycomb w4 wolff area-helicity v01.py` (Review-Runde 3: v2-Waechter len(keep) >= 3, S0-Grenzfall (Block startet im Budget -> zaehlt) dokumentiert; committeter Report regeneriert unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| DAA3AC8DA4AE8730 | 2026-11-21 | src | repo-native: `src/260926 PHY048 square pipeline validation v01.py` (Review-Runde 3: Pin-Kommentar fuer fork-Worker korrigiert; supersediert vorherige Zeile fuer diesen Pfad) |
| 8759A628AF5F58E1 | 2026-11-21 | tests | repo-native: `tests/test_codex75_review_findings.py` (Review-Runde 3: Import-Sonde misst den Pin beim ersten numpy-Import (6 Module + Positivkontrolle), macOS-Pool, S0-Grenzfall, v2-Waechter, Pool wirklich benutzt; 82 Tests, 37/37 Guard-Mutanten rot; supersediert vorherige Zeile fuer diesen Pfad) |
| 9EEEACB07BFA0353 | 2026-11-21 | spec | repo-native: `spec/261121 PHI HEX phy052 w4 v03 mixing pilot preregistration v01.md` (VOR jeder Pilot-Datennahme: Vorregistrierung PHY052 (Design aus Drive 007acc2/05_REVIEW_BUNDLE `PhiHex_W4_v03_Audit_Hardening_v3_2026-10-04.zip`, SHA-256 003ce2d14c68dcdb..., mit Korrekturen; Gate rhat/ess_bulk/Zweistart-z)) |
| F180E552C567EF13 | 2026-11-21 | src | repo-native: `src/261121 PHY052 honeycomb correlation-ratio mixing pilot v01.py` (PHY052 Mixing-Pilot; Diagnostik portiert aus stan-dev/posterior R/convergence.R (abgerufen 2026-11-21), gegen arviz-stats 1.3.3 validiert; Kernel PHY049 (VAL-BIT)) |
| CAE68991FC65D4AE | 2026-11-21 | tests | repo-native: `tests/test_phy052_mixing_pilot.py` (Gates PHY052 (Spec-Bindung, Golden-Werte arviz, AR(1)-Orakel, fail-closed, Kalt/heiss-Design, Entscheid/Freigabe, Mini-Lauf)) |
| 297A56ECE569A9F0 | 2026-11-21 | tests/data | repo-native: `tests/data/phy052_arviz_golden.json` (Referenzwerte rhat/ess_bulk aus arviz-stats 1.3.3 (numpy 2.5.5) auf RandomState-Daten) |
| BEAE381BECB7033B | 2026-11-21 | results | repo-native: `results/261121 PHY052 honeycomb correlation-ratio mixing pilot report.json` (PHY052-Pilotlauf 2026-11-21 nach Prereg a79c981, MIXING_PILOT_PASS 9/9; Linux py3.13 numba 0.68.1, BLAS 1 Thread) |
| 76096479FE36D4F4 | 2026-11-21 | results | repo-native: `results/261121 PHY052 honeycomb correlation-ratio mixing pilot report.txt` (Textfassung des PHY052-Pilot-Reports) |
| 26BB4E037E807F42 | 2026-11-21 | src | repo-native: `src/261121 PHY053 w4 v03 release and adjudication runner v01.py` (W4-v03-Runner: Freigabe (PHY052 + PHY049-Preflight), Produktion PHY049, Adjudikation nur via PHY050.assess_production; nicht im Produkt-Fingerprint) |
| 6D3A534E31C81FD0 | 2026-11-21 | tests | repo-native: `tests/test_phy053_release_adjudication.py` (Gates PHY053: Freigabe, Sperre, unveraenderte PHY050-Adjudikation, Fingerprint-Abgrenzung) |
| 68EB7EAEB48E791E | 2026-11-21 | results | repo-native: `results/260927 PHY049 honeycomb correlation-ratio production.json` (W4-v03-Produktion 2026-11-21 03:17-06:45 UTC auf Kopf 1c2b873, freigegeben durch PHY053 (PHY052 PASS + Preflight), COMPLETE 1740/1740, Wall 12446 s, linux x86_64, py3.13.18, numpy 2.5.5, numba 0.68.1, Backend numba; Fingerprint PHY031/045/049/050 + v03/v03a im Produkt) |
| C1340480337B2A6A | 2026-11-21 | results | repo-native: `results/261121 PHY053 w4 v03 production adjudication report.json` (Adjudikation nur via PHY050.assess_production (n_boot 1000): G0 PASS, G4 PASS, Primaer nicht quotierbar -> INCONCLUSIVE (NR-PHY049-01)) |
| C8686610E54C5501 | 2026-11-21 | results | repo-native: `results/261121 PHY053 w4 v03 production adjudication report.txt` (Textfassung der W4-v03-Adjudikation) |
| D59DF5C58526A91B | 2026-11-21 | results | repo-native: `results/261121 PHY053 w4 v03 post-hoc collapse diagnostic.json` (NACHTRAEGLICH, nicht entscheidend: Profilbreite 0.015 > 0.012, akzeptierte T0 0.566..0.581 bis an die Suchgrenze; Minimum 0.5753 ist kein T_BKT) |
| 9AF78E790F07F4E2 | 2026-11-21 | results | repo-native: `results/261121 PHY053 w4 v03 post-hoc collapse diagnostic.txt` (Textfassung der nachtraeglichen Collapse-Diagnostik) |
| C931484B9DFEBBB3 | 2026-11-21 | src | repo-native: `src/261121 PHY053 w4 v03 release and adjudication runner v01.py` (+ posthoc_collapse_diagnostic (gleiche Gitter wie PHY050, post hoc markiert) und CLI posthoc; Freigabe/Produktion/Adjudikation unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 38177499750DE6CA | 2026-11-21 | tests | repo-native: `tests/test_phy053_release_adjudication.py` (+ Bindung Adjudikation an Produkt-SHA und Pilot-Report, Label-Gate-Konsistenz, Post-hoc-Markierung; supersediert vorherige Zeile fuer diesen Pfad) |
| 8C75D0A672B6F3BB | 2026-11-21 | src | repo-native: `src/260926 PHY044 honeycomb wl calibration v01.py` (Codex #75 P2 (nach Merge): Rezept uebernimmt lnf_final/Prod-Faktor aus _LEVER_VARIANTS, WL-Projektion mit gemessenem Kostenfaktor bei anderer Toleranz; committeter Report unberuehrt; supersediert vorherige Zeile fuer diesen Pfad) |
| 6DA98F4B4DC7E808 | 2026-11-21 | src | repo-native: `src/260928 PHY051 triangular kagome area-helicity crosscheck v01.py` (Codex #75 P1 (nach Merge): _pool delegiert an PHY045.job_pool (kein fork auf macOS); Reports regenerieren unveraendert; supersediert vorherige Zeile fuer diesen Pfad) |
| 1F7C7CAA3F8638C8 | 2026-11-21 | tests | repo-native: `tests/test_phy044_wl_calibration.py` (+ Rezept-Toleranz der gewaehlten Variante, WL-Kostenskalierung, Variantentabelle; supersediert vorherige Zeile fuer diesen Pfad) |
| 9145FB1ECD081414 | 2026-11-21 | tests | repo-native: `tests/test_phy051_area_crosscheck.py` (Pool-Test: Delegation an PHY045.job_pool, kein fork auf macOS, fork unter Linux; supersediert vorherige Zeile fuer diesen Pfad) |
| B0B9E42E1631CA6B | 2026-11-21 | tests | repo-native: `tests/test_codex75_review_findings.py` (+ PHY051 in Pool-Quelltextschranke und Forkserver-Ende-zu-Ende-Test; supersediert vorherige Zeile fuer diesen Pfad) |
| F3989682A73F1718 | 2026-12-23 | src | repo-native: `src/261223 PHY054 gauss torus reference and rg-flow estimator v01.py` (exakte Gauss-Torus-Referenzen, RG-Fluss-Schaetzer; Orakel Hasenbusch 2005) |
| D9E15579256C0182 | 2026-12-23 | src | repo-native: `src/261223 PHY055 wolff stopping-rule audit v01.py` (Audit O2 Wolff-Stoppregel, verzerrungsfreier Kernel, VAL-BIT) |
| 00DED212559DA640 | 2026-12-23 | src | repo-native: `src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py` (Kampagnen control/honeycomb und Schaetzer W4 v04) |
| 48492C84290CC35E | 2026-12-23 | src | repo-native: `src/261223 PHY057 w4 v04 adjudication v01.py` (Adjudikation W4 v04) |
| F08E7C351AA62E2F | 2026-12-23 | tests | repo-native: `tests/test_phy054_057_w4_v04.py` (Tests PHY054-057) |
| 09A0C9B9A4D7E181 | 2026-12-23 | src | repo-native: `src/261223 PHY054 gauss torus reference and rg-flow estimator v01.py` (Schaetzer mit l0(T); supersediert vorherige Zeile fuer diesen Pfad) |
| F679830E2E43CFF2 | 2026-12-23 | src | repo-native: `src/261223 PHY056 w4 v04 unbiased helicity rg-flow v01.py` (Schaetzer am Kontrollgitter eingefroren; supersediert vorherige Zeile fuer diesen Pfad) |
| E8F027FC844FCFBB | 2026-12-23 | src | repo-native: `src/261223 PHY057 w4 v04 adjudication v01.py` (Gates G0-G7; supersediert vorherige Zeile fuer diesen Pfad) |
| 40A78CD3457DED30 | 2026-12-23 | tests | repo-native: `tests/test_phy054_057_w4_v04.py` (Tests an eingefrorenen Schaetzer angepasst; supersediert vorherige Zeile fuer diesen Pfad) |
| 80FABBB3BCDDCF5D | 2026-12-23 | spec | repo-native: `spec/261223 PHI HEX O2 wolff stopping rule v01.md` (Befund Audit O2) |
| 5065041C0A9A9A38 | 2026-12-23 | spec | repo-native: `spec/261223 PHI HEX w4 honeycomb preregistration v04 rg-flow.md` (Vorregistrierung W4 v04, vor den Honeycomb-Daten) |
| 9165DF1CA6AF800E | 2026-12-23 | results | repo-native: `results/261223 PHY055 wolff stopping-rule audit report.json` (Audit O2, scale=4, OVERALL PASS) |
| 8F87A16094BA31F2 | 2026-12-23 | results | repo-native: `results/261223 PHY055 wolff stopping-rule audit report.txt` (Textfassung Audit O2) |
| 67525E326DB16204 | 2026-12-23 | results | repo-native: `results/261223 PHY056 square-skew control production.json` (Kontrollkampagne 6 L x 11 T x 16 Seeds, Wall 1857 s; Schaetzerdateien im Produkt = Stand 238f44c, Kernel unveraendert) |
| 1C9403BECAEBA2A2 | 2026-12-23 | src | repo-native: `src/261223 PHY058 post-hoc O2 impact and legacy refit v01.py` (nachtraegliche Diagnose O2-Wirkung auf W4 v03, Neu-Fit alter Upsilon-Daten; noch ohne Report) |
| F39F151279EC9BBB | 2026-12-23 | results | repo-native: `results/261223 PHY056 honeycomb w4 v04 production.json` (UNVOLLSTAENDIGER Checkpoint der laufenden W4-v04-Produktion, complete=false, nicht auswertbar; wird durch das vollstaendige Produkt supersediert) |
| E2C5C2B3C0D45BFE | 2026-12-23 | results | repo-native: `results/261223 PHY056 honeycomb w4 v04 production.json` (UNVOLLSTAENDIGER Checkpoint (L=32,48,72), complete=false, nicht auswertbar; supersediert vorherige Zeile fuer diesen Pfad) |
| 37ECD360B48627DA | 2026-12-23 | results | repo-native: `results/261223 PHY056 honeycomb w4 v04 production.json` (UNVOLLSTAENDIGER Checkpoint (L=32,48,72,108), complete=false, nicht auswertbar; supersediert vorherige Zeile fuer diesen Pfad) |
| DBB49C486E18A817 | 2026-12-23 | src | repo-native: `src/261223 PHY058 post-hoc O2 impact and legacy refit v01.py` (Teil (c) Matching gegen das Quadratgitter, Eingabe-SHA-256 im Report; geschrieben vor Auswertung der v04-Honeycomb-Daten; supersediert vorherige Zeile fuer diesen Pfad) |
| 3334125827C310B6 | 2026-12-23 | tests | repo-native: `tests/test_phy058_posthoc_and_o2_guard.py` (6 Tests: O2-Waechter, Matching-Rueckgewinnung, Altdaten-Kontrolle) |
| 829A49BE7B238EE6 | 2026-12-23 | results | repo-native: `results/261223 PHY056 honeycomb w4 v04 production.json` (UNVOLLSTAENDIGER Checkpoint (L=32..160), complete=false, nicht auswertbar; supersediert vorherige Zeile fuer diesen Pfad) |
| 5A6B7B3F1F19CA2A | 2026-12-23 | results | repo-native: `results/261223 PHY056 honeycomb w4 v04 production.json` (W4-v04-Produktion VOLLSTAENDIG, 6 L x 13 T x 16 Seeds = 1248 Zeilen, complete=true; supersediert die Checkpoint-Zeilen fuer diesen Pfad) |
| CE5A2E04166FF202 | 2026-12-23 | src | repo-native: `src/261223 PHY058 post-hoc O2 impact and legacy refit v01.py` (Teil (d) hoeherer Fluss-Term, nach Sicht des Ergebnisses ergaenzt; supersediert vorherige Zeile fuer diesen Pfad) |
| 0D3FBC433034827A | 2026-12-23 | spec | repo-native: `spec/261223 PHI HEX O2 wolff stopping rule v01.md` (Nachtrag grosse L, Modulliste verweist auf Waechter-Test; supersediert vorherige Zeile fuer diesen Pfad) |
| 4C749561195A8018 | 2026-12-23 | tests | repo-native: `tests/test_phy058_posthoc_and_o2_guard.py` (10 Tests, dazu Bindung Produkt/Code/Verdikt; supersediert vorherige Zeile fuer diesen Pfad) |
| 9A9D35792C64E802 | 2026-12-23 | results | repo-native: `results/261223 PHY057 w4 v04 adjudication report.json` (Adjudikation W4 v04, LOW_POSITION, G0-G7 PASS) |
| 40B78B82C885FCD8 | 2026-12-23 | results | repo-native: `results/261223 PHY057 w4 v04 adjudication report.txt` (Textfassung) |
| A9E60AC76CE83A6B | 2026-12-23 | results | repo-native: `results/261223 PHY058 post-hoc O2 impact report.json` (nachtraegliche Diagnose, Teile a-d) |
| 932D816642881D0D | 2026-12-23 | results | repo-native: `results/261223 PHY058 post-hoc O2 impact report.txt` (Textfassung) |
| 986B3097022616EF | 2026-12-24 | src | repo-native: `src/261224 PHY059 w5 triangular kagome unbiased rg-flow v01.py` (W5 Geometrie, Kampagnen, Schaetzer, Adjudikation; eingefroren ab Messbeginn) |
| B80AF823AF651EA8 | 2026-12-24 | spec | repo-native: `spec/261224 PHI HEX w5 triangular kagome preregistration v01.md` (Vorregistrierung W5, vor den Daten) |
| AB2FC9409755066C | 2026-12-24 | tests | repo-native: `tests/test_phy059_w5.py` (22 Tests) |
| 15D392692B5237A4 | 2026-12-24 | results | repo-native: `results/261224 PHY059 geometry audit.json` (Geometrie-Audit L=16, PASS) |
| 6CB3C9CF17D2FBC9 | 2026-12-24 | src | repo-native: `src/261224 PHY060 naive crossing bias diagnostic v01.py` (explorativ; per-Site-Hypothese triangular vor den W5-Daten notiert) |
| 8542E94107F35708 | 2026-12-24 | tests | repo-native: `tests/test_phy060_naive_crossing.py` (4 Tests) |
| B99FD04D2BD09164 | 2026-12-24 | results | repo-native: `results/261224 PHY059 triangular w5 production.json` (W5 triangular: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=32; supersediert fruehere Zeilen fuer diesen Pfad) |
| A20DBA477FEBD19A | 2026-12-24 | results | repo-native: `results/261224 PHY059 triangular w5 production.json` (W5 triangular: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=32/48; supersediert fruehere Zeilen fuer diesen Pfad) |
| 1172CBF7A1509A89 | 2026-12-24 | results | repo-native: `results/261224 PHY059 triangular w5 production.json` (W5 triangular: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=32/48/72; supersediert fruehere Zeilen fuer diesen Pfad) |
| 4C9F10E018114BEE | 2026-12-24 | results | repo-native: `results/261224 PHY059 triangular w5 production.json` (W5 triangular: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=32/48/72/108; supersediert fruehere Zeilen fuer diesen Pfad) |
| A820B2C4267BBB02 | 2026-12-24 | results | repo-native: `results/261224 PHY059 triangular w5 production.json` (W5 triangular: VOLLSTAENDIG, L=32/48/72/108/160/240; supersediert fruehere Zeilen fuer diesen Pfad) |
| C28376973B893EB0 | 2026-12-24 | results | repo-native: `results/261224 PHY059 kagome w5 production.json` (W5 kagome: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=24/36; supersediert fruehere Zeilen fuer diesen Pfad) |
| 41A706D9FC1315A1 | 2026-12-24 | results | repo-native: `results/261224 PHY059 kagome w5 production.json` (W5 kagome: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=24/36/52; supersediert fruehere Zeilen fuer diesen Pfad) |
| 6F58C85564CD4C34 | 2026-12-24 | results | repo-native: `results/261224 PHY059 kagome w5 production.json` (W5 kagome: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=24/36/52/76; supersediert fruehere Zeilen fuer diesen Pfad) |
| 3179CDB7E22967F9 | 2026-12-24 | results | repo-native: `results/261224 PHY059 kagome w5 production.json` (W5 kagome: UNVOLLSTAENDIGER Checkpoint, nicht auswertbar, L=24/36/52/76/112; supersediert fruehere Zeilen fuer diesen Pfad) |
| 97D49C2349EEE6D1 | 2026-12-24 | results | repo-native: `results/261224 PHY059 kagome w5 production.json` (W5 kagome: VOLLSTAENDIG, L=24/36/52/76/112/168; supersediert fruehere Zeilen fuer diesen Pfad) |
| D0696C080C7911F4 | 2026-12-24 | tests | repo-native: `tests/test_phy059_w5_products.py` (Bindung Produkt/Code/Verdikt W5) |
| 393C2FD75A6B07A0 | 2026-12-24 | results | repo-native: `results/261224 PHY059 w5 adjudication report.json` (W5 Adjudikation, G0 bis G7 PASS auf beiden Gittern) |
| 97C90DB77EB8848F | 2026-12-24 | results | repo-native: `results/261224 PHY059 w5 adjudication report.txt` (Textfassung) |
| 5C58A0CA3610E515 | 2026-12-24 | results | repo-native: `results/261224 PHY060 naive crossing bias report.json` (explorativ) |
| EA67F33D957F19AA | 2026-12-24 | results | repo-native: `results/261224 PHY060 naive crossing bias report.txt` (Textfassung) |
| A29373C3B9CFA5C1 | 2026-12-24 | tests | repo-native: `tests/test_phy059_w5_products.py` (bekannte Grenze der Adjudikation ergaenzt; supersediert fruehere Zeile fuer diesen Pfad) |
