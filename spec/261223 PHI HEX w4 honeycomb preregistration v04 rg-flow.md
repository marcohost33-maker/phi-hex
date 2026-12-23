# W4 v04 - Vorregistrierung: T_BKT honeycomb, verzerrungsfrei, RG-Fluss

> **Status:** VORREGISTRIERT 2026-12-23, vor jeder Honeycomb-Messung der
> PHY056-Kampagne. Coworker Research / Coworkerz. Bezug: Issue #45,
> NR-PHY049-01.

## 1. Frage
Liegt T_BKT(honeycomb, J = k_B = 1, H = -sum cos) in der unteren Lage
(W4 v02: 0.5649(40)) oder in der oberen Lage (publizierte MC-Werte
0.572 bis 0.576)?

## 2. Offenlegung (vor diesem Dokument gesehen)
- W4-v02- und W4-v03-Daten. Nachtraeglich, explorativ: RG-Fluss-Fit auf
  PHY046-Upsilon ergibt 0.5656 bis 0.5667, Fits auf PHY049-R etwa 0.572 bis
  0.577. Der Widerspruch fuehrte zu Audit O2 (Stoppregel).
- Kurze Honeycomb-Pilotlaeufe mit dem korrigierten Kernel: T = 0.56 (L = 48,
  96, 192), T = 0.57 (L = 16), T = 0.585 (L = 48). Seeds disjunkt, nicht Teil
  der Auswertung.
- Die Erwartung ist also **nicht blind**: sie liegt bei etwa 0.566.
- Der Schaetzer wurde am Kontrollgitter gewaehlt. Zuerst war ein Fit ohne r
  vorgesehen (chi2/dof 3.8, T_c 0.8921); mit r: 0.82, T_c 0.8920.

## 3. Messung
Kernel PHY055, 3 Wolff-Cluster je Messung (fest), 400 Vorlauf-Sweeps,
16 Seeds je Punkt, gerade Seeds geordnet, ungerade zufaellig gestartet.
L = 32, 48 (20000 Messungen je Seed), 72, 108 (10000), 160, 240 (5000);
T = 0.548 bis 0.584 in Schritten 0.003. Seeds 562_000_000 + 10000 L + 100 k + s.
Alle Zellen werden gemessen; kein vorzeitiger Abbruch nach Sicht.

## 4. Schaetzer (fix)
Upsilon je Flaeche -> K_eff ueber die exakte Gauss-Torus-Formel (PHY054) ->
X = pi K_eff/2 - 1. Fit X(L,T) mit dem Kosterlitz-Fluss, Parameter
(Tc, a, l0, q, r); Fenster L >= 48, -0.05 < X < 0.20. Varianten: `VARIANTS`
in PHY056 (L_min 32/70, X-Fenster, X^3-Term mit/ohne r, 1/L^2-Term).
sigma_tot^2 = stat^2 + (max. Variantenabstand)^2 + (Kontrollabweichung)^2.

## 5. Kontrolle (bereits gemessen)
Quadratgitter auf fast hexagonalem Torus, gleicher Kernel und Schaetzer:
T_c = 0.89201, Soll 1/1.1199 = 0.89294, Abweichung -0.10 %. Die Abweichung ist
statistisch signifikant (hoehere Log-Korrekturen); sie wird nicht korrigiert,
sondern voll als Fehler gezaehlt.

## 6. Gates (alle noetig, sonst INCONCLUSIVE)
G0 Schaetzer-Code und Spec unveraendert seit Messbeginn; G1 Audit O2 PASS;
G2 gleicher Kernel wie Kontrolle; G3 |Kontrollabweichung| <= 0.2 %;
G4 chi2/dof <= 2, kein Parameter am Rand; G5 sigma_tot <= 0.002;
G6 rms z(kalt-heiss) <= 1.35; G7 <X_R - X_Y> gleich dem Kontrollwert bis auf
0.005 + 3 SE (X_R: normierungsfrei aus G(L/2)/G(L/4) derselben Laeufe).

## 7. Entscheid
T + 2 sigma < 0.570 -> LOW_POSITION; T - 2 sigma > 0.570 -> HIGH_POSITION;
sonst INCONCLUSIVE. Schwellen werden nach Sicht nicht geaendert.

## 8. Power
Synthetisch (PHY056-Design, Rauschen aus Piloten): statistischer Fehler rund
1e-4, Rueckgewinnung von 0.566, 0.5725 und 0.576 ohne erkennbare Verzerrung.
Dominant ist die Modellsystematik, aus der Kontrolle rund 0.0006. Der Abstand
beider Lagen (rund 0.009) ist damit mehr als zehnfach aufgeloest.

## 9. Grenzen
Kein "Bestwert"-Claim: der braucht Cross-Family-Review. LOW/HIGH ist eine
Aussage ueber dieses Modell und diese Pipeline, nicht ueber Fehler in
publizierten Arbeiten.
