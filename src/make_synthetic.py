"""
Create a synthetic (fake) dataset with the same structure as the real one.

Why
---
The real participant data cannot be shared. This file lets anyone run the
notebook from start to finish. No row in the synthetic file belongs to a
real person: every value is randomly generated.

How
---
For each genotype group (RR, RX, XX), the script:
- draws the numeric variables from a multivariate normal distribution with
  the group's mean and covariance (so the variables keep similar
  relationships to each other);
- draws each categorical variable from the group's category frequencies.

Results from the synthetic data will be close to, but not the same as,
the published results. That is expected.

Usage
-----
    python src/make_synthetic.py <clean_private.csv> <synthetic_output.csv>
"""

import sys

import numpy as np
import pandas as pd

NUMERIC = [
    "age", "bmi",
    "card1_time", "card1_errors", "card2_time", "card2_errors",
    "card3_time", "card3_errors", "card4_time", "card4_errors",
    "elbow_flexion_reps", "sit_to_stand_reps", "tug_seconds", "walk_6min_m",
]
CATEGORICAL = [
    "sex", "education", "nutritional_status", "fall_12m",
    "elbow_flexion_class", "sit_to_stand_class", "tug_class", "walk_6min_class", "gffi_group",
]
# Plausible limits so the fake values stay realistic
LIMITS = {
    "age": (60, 90), "bmi": (16, 50),
    "card1_time": (6, None), "card2_time": (6, None), "card3_time": (10, None), "card4_time": (5, None),
    "card1_errors": (0, None), "card2_errors": (0, None), "card3_errors": (0, None), "card4_errors": (0, None),
    "elbow_flexion_reps": (5, None), "sit_to_stand_reps": (3, None),
    "tug_seconds": (3, None), "walk_6min_m": (150, None),
}
WHOLE_NUMBERS = ["age", "card1_errors", "card2_errors", "card3_errors", "card4_errors",
                 "elbow_flexion_reps", "sit_to_stand_reps", "walk_6min_m"]


def make_synthetic(real: pd.DataFrame, seed: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    parts = []
    for genotype, group in real.groupby("genotype"):
        n = len(group)
        numeric = group[NUMERIC].dropna()
        fake = pd.DataFrame(
            rng.multivariate_normal(numeric.mean(), numeric.cov(), size=n),
            columns=NUMERIC,
        )
        for col in CATEGORICAL:
            freq = group[col].value_counts(normalize=True)
            fake[col] = rng.choice(freq.index.to_numpy(), size=n, p=freq.to_numpy())
        fake["genotype"] = genotype
        parts.append(fake)

    synthetic = pd.concat(parts, ignore_index=True)
    for col, (low, high) in LIMITS.items():
        synthetic[col] = synthetic[col].clip(lower=low, upper=high)
    synthetic[WHOLE_NUMBERS] = synthetic[WHOLE_NUMBERS].round().astype(int)
    synthetic[["bmi", "card1_time", "card2_time", "card3_time", "card4_time", "tug_seconds"]] = (
        synthetic[["bmi", "card1_time", "card2_time", "card3_time", "card4_time", "tug_seconds"]].round(2)
    )
    # Shuffle rows so the file is not ordered by group
    return synthetic.sample(frac=1, random_state=seed).reset_index(drop=True)[["genotype"] + CATEGORICAL[:4] + NUMERIC + CATEGORICAL[4:]]


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    real = pd.read_csv(sys.argv[1])
    synthetic = make_synthetic(real)
    synthetic.to_csv(sys.argv[2], index=False)
    print(f"Saved {len(synthetic)} synthetic rows to {sys.argv[2]}")
