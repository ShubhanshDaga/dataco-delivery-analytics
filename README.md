# DataCo | Supply chain and delivery risk

Where do shipping promises fail, and does a multivariable model beat shipping mode alone?

**[Explore dashboard](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco.html) · [Download full project](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco.zip) · [Kaggle source](https://www.kaggle.com/datasets/shashwatwork/dataco-smart-supply-chain-for-big-data-analysis)**

SQLite · Python · pandas · SciPy · scikit-learn · Power BI

[![Regional delay map and late order counts](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco.jpg)](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco.html)

## Findings

- **180,519 line items** collapsed to 65,752 orders. After removing 2,855 cancellations, **57.31%** were late.
- Standard Class accounted for **14,995 delays** despite the lowest late rate.
- Every First Class order was late. Audit the one-day service definition before interpreting the model.
- On **12,580 later orders**, logistic regression scored **0.748 ROC AUC** versus 0.744 using shipping mode alone.

<details>
<summary>Loss exposure and shipping mode comparison</summary>

![Loss exposure and shipping mode comparison](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco-risk.jpg)

</details>

![Two-page visual briefing from the analysis](https://shubhansh-daga-analytics.evenpier513.chatgpt.site/dataco.gif)

## Reproduce the results

Extract the Kaggle archive into a local data/ folder. Use Python 3.11 or 3.12 from the repository root.

```sh
python -m pip install pandas numpy scipy scikit-learn
python analyse.py data
python dashboard/build.py
```

[SQL views](sql/analysis.sql) · [Analysis notebook](notebooks/analysis.ipynb) · [Offline dashboard](dashboard/index.html) · [Recommendations](insights.md)

The download includes results, a PDF briefing, chart images and an editable two-page Power BI project. Open the .pbip inside dashboard/PowerBI and refresh the embedded Power Query tables. The project definitions were structurally checked. Rendering in Power BI Desktop is unverified. The web dashboard and visual briefing are separate snapshots of the same analysis.

The interactive map covers 23 regions with filters for all four shipping modes. The model omits post-shipment fields. Category rates count distinct orders per category, so category counts are not additive.

Data credit goes to DataCo Global, with the Kaggle distribution by Shashwat. [Natural Earth](https://www.naturalearthdata.com/) supplied the public-domain land outlines.
