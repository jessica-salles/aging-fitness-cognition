# Functional fitness, genetics and executive function in older adults

**A learning project: reproducing a published study with Python**

> This project is for learning purposes and for practicing my skills. It reproduces my first-author paper from my PhD, which I originally analyzed in SPSS: I redid the whole analysis in Python. It makes **no new scientific claims** and **no causal claims**. The participant data are confidential and are **not** in this repository.

## The question

Is the ACTN3 polymorphism (a common genetic variant linked to muscle performance) associated with functional fitness and executive function in older adults?

The study included 347 adults aged 60 and older from a community center in Mogi das Cruzes, São Paulo state, Brazil. Each person had:

- a genetic test (genotype RR, RX or XX);
- physical fitness tests from the Senior Fitness Test (elbow flexion, sit-to-stand, Timed Up and Go, 6-minute walk);
- the Stroop test, which measures executive function.

## What I did

1. **Data cleaning.** I removed every identifying column, gave the variables short English names, recoded the categories and handled missing values ([`src/prepare_data.py`](src/prepare_data.py)).
2. **Descriptive statistics and visualization.** I looked at distributions, group summaries and correlations using pandas, matplotlib and seaborn.
3. **Statistical tests.** I ran ANOVA, chi-square, ANCOVA (adjusted for age) and multiple linear regression using SciPy and statsmodels.
4. **Checking against the paper.** I compared 18 key numbers with the published article. 17 match within rounding. Getting there required finding four classification details in the spreadsheet (three blank walk-test classifications and one borderline sit-to-stand result), which are corrected from a private file. The 18th value (the card 3 F test) could not be reproduced exactly; its means match and the age-adjusted test reaches the same conclusion.
5. **Privacy.** I created a synthetic dataset so anyone can run the code without the real data ([`src/make_synthetic.py`](src/make_synthetic.py)).

## Main results

These results agree with the published paper.

- The three genotype groups were similar in age, BMI, nutritional status and education.
- Genotype was **not** associated with strength, aerobic capacity or fitness classification.
- On the Stroop interference card, **age** and **education** were the strongest factors. Each extra year of age added about 0.7 seconds. People with 12 or more years of study were about 18 seconds faster than people who never studied.
- RX and XX carriers were about 5 seconds faster than RR carriers. However, this result is borderline (p ≈ 0.05) and needs confirmation in other samples.

![Association with Stroop card 3 time](reports/figures/regression_coefficients.png)

## Limitations

- **Cross-sectional design.** These are associations, **not causes**.
- **Convenience sample** from a single community center.
- The regression explains about 20% of the variation in Stroop time.

## How to run it

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook analysis.ipynb
```

By default, the notebook uses `data/synthetic/synthetic_sample.csv`. The results you get will be close to the ones shown, but not identical, because the data are simulated.

## Repository structure

```
├── data/synthetic/        Synthetic (fake) data with the same structure as the real data
├── notebooks/             The full analysis, step by step
├── reports/figures/       Charts produced by the notebook
└── src/                   Data cleaning and synthetic data scripts
```

## Tools

Python · pandas · NumPy · matplotlib · seaborn · SciPy · statsmodels · Jupyter

## Reference

Henrique JS, Braga PLG, Almeida SS, Nunes NSP, Benfato ID, Arida RM, de Oliveira CAM, Gomes da Silva S (2022). Effect of the ACTN-3 gene polymorphism on functional fitness and executive function of elderly. *Frontiers in Aging Neuroscience* 14:943934. https://doi.org/10.3389/fnagi.2022.943934
