# W5 - Vorregistrierung: T_BKT triangular und kagome, verzerrungsfrei

> **Status:** VORREGISTRIERT 2026-12-24, vor jeder Messung der W5-Kampagne.
> Coworker Research / Coworkerz. Code: PHY059. Vorlaeufer: W4 v04 (honeycomb),
> Audit O2 (Wolff-Stoppregel).

## 1. Fragen (H = -sum cos, J = k_B = 1)
1. **triangular:** Liegt T_BKT bei der Hochtemperaturreihe (1.4654(17),
   arXiv:0806.1496) oder bei der Helicity-Literatur (1.418(2))? Die Reihe
   kommt ohne Monte Carlo, Torus und Upsilon aus. Sie ist damit die erste
   Aussenprobe der Methode, die auch honeycomb traegt.
2. **kagome:** Liegt T_BKT unter oder ueber 0.825 (arXiv:2501.07388, "rough
   estimate" ohne Fehlerangabe)?

## 2. Offenlegung (vorher bekannt)
- PHY051 (alte Stoppregel): 1.4635(74) und die kagome-Reports. Neu-Fit dieser
  Daten in PHY058: triangular 1.4651, kagome 0.8153. **Nicht blind:**
  erwartet werden 1.465 und 0.815.
- Vor diesem Dokument liefen nur Tests (L = 8), ein Zeitpilot ohne
  Auswertung der Observablen und das Geometrie-Audit bei L = 16.
- Literaturwerte sind aus Such-Auszuegen, nicht aus den Volltexten.

## 3. Messung
Kernel PHY055, 3 Wolff-Cluster je Messung (fest), 400 Vorlauf-Sweeps, 16 Seeds
je Punkt, gerade geordnet, ungerade zufaellig gestartet. 13 Temperaturen.

| Gitter | L (Zellen), Messungen je Seed | T |
|---|---|---|
| triangular | 32, 48 (20000); 72, 108 (10000); 160, 240 (5000) | 1.4200 bis 1.5100, Schritt 0.0075 |
| kagome | 24, 36 (20000); 52, 76 (10000); 112, 168 (5000) | 0.7900 bis 0.8404, Schritt 0.0042 |

Kagome-Zellen sind 2 Abstaende breit, daher kleinere L. Seeds
591_000_000 bzw. 594_000_000 + 10000 L + 100 k + s. Kein vorzeitiger Abbruch.

## 4. Schaetzer (fix)
Wie W4 v04: Upsilon je Flaeche -> K_eff (Gauss-Torus) -> X -> Kosterlitz-Fluss
mit (Tc, a, l0, q, r), -0.05 < X < 0.20, L >= 48 (triangular) bzw. 36 (kagome).
Zellen mit Upsilon/T < 0.40 (X < -0.36, tief ungeordnet) werden nicht umgekehrt.
sigma_tot^2 = stat^2 + (max. Variantenabstand)^2 + (Kontrollabweichung)^2.
Zehn Varianten: die acht aus v04 (L-Fenster 32/70 bzw. 24/52), dazu
- `flow_g`: hoehere Ordnung im Fluss, dX/dl = -2 (X^2 - t)(1 + g X);
- `match_square`: Matching gegen die gemessene kritische Kurve des
  Quadratgitters, Glaettung nur im Fenster +-2 % um T_c.

Vor den Daten gefunden: das Matching aus PHY058 glaettet ueber das ganze
T-Gitter und ist am Rand bis 0.45 % falsch (synthetisch). Hier ersetzt; das
honeycomb-Resultat aendert sich nicht (0.5659).

## 5. Gates (alle noetig, sonst INCONCLUSIVE)
G0 Code (Messung, Schaetzer, Adjudikation) und Spec unveraendert seit
Messbeginn; G1 Audit O2 und Geometrie-Audit PASS (feste Clusterzahl gegen
Metropolis + Ueberrelaxation, alle |z| < 4); G2 gleicher Kernel wie Kontrolle;
G3 |Kontrollabweichung| <= 0.2 %; G4 chi2/dof <= 2, kein Parameter am Rand;
G5 sigma_tot <= 0.35 % von T_BKT; G6 rms z(kalt-heiss) <= 1.35;
G7 <X_R - X_Y> gleich dem Kontrollwert bis auf 0.005 + 3 SE.

## 6. Entscheid
Trennwert triangular 1.440, kagome 0.825. T + 2 sigma darunter ->
LOW_POSITION; T - 2 sigma darueber -> HIGH_POSITION; sonst INCONCLUSIVE.

Aussenprobe triangular, z gegen die Reihe mit kombiniertem Fehler: |z| <= 2
EXTERNAL_CONSISTENT, <= 3 EXTERNAL_TENSION, sonst EXTERNAL_INCONSISTENT. Ein
INCONSISTENT stellt auch W4 v04 in Frage und wird so berichtet.

## 7. Grenzen
Kein "Bestwert"-Claim ohne Cross-Family-Review. Das Verdikt gilt fuer dieses
Modell und diese Pipeline, nicht fuer Fehler in publizierten Arbeiten. Die
Kontrolle ist dieselbe wie in W4 v04 (nicht unabhaengig neu gemessen).
Schwellen werden nach Sicht nicht geaendert.
