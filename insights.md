## Where should operations intervene first?

1. **Audit the one-day promise.** All 9,602 uncancelled First Class orders were marked late. Verify the source definition and service cutoff before attributing the result to a carrier.
2. **Tackle high volume.** Standard Class had the lowest delay rate (39.85%) yet accounted for 14,995 late orders. A one percentage point improvement at this volume represents about 376 orders. This is a scenario, not an observed improvement.
3. **Review Western Europe.** The region recorded 5,585 delays and 246,348 source units in gross losses on delayed, loss-making orders. Investigate product mix, discounting and shipping claims before estimating avoidable costs.
4. **Benchmark a basic alert.** Test shipping-mode rules against the full model at the same review capacity. Measure precision, missed delays and staff time before deployment.

### Model diagnostics

The association between mode and delay was strong in this sample (chi-square 14,530.75, 3 degrees of freedom, p < 0.001, Cramér’s V 0.481). Units and basket amount had small linear correlations with delay (−0.001 and −0.005). Scheduled days encode mode in this dataset.

A logistic model used shipping mode, region, segment, units and amount. The first 49,934 orders trained the model. A seven-day gap excluded 383 orders, then the last 12,580 formed the test set beginning 10 July 2017. Full versus mode-only ROC AUC was 0.748 versus 0.744 and Brier score was 0.18794 versus 0.18796. This is a small gain on a single chronological split. The deterministic First Class label can inflate apparent performance.

Excluded fields include actual transit duration, shipping date, final status, realised profit and the target itself. Customer identifiers are never loaded. Gross loss sums the magnitude of negative order profit after aggregating line profit. It does not measure the causal cost of shipping delays. Damage, returns and packaging costs are unavailable. Regional markers are illustrative, using a Natural Earth basemap.
