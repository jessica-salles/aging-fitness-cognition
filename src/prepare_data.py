"""
Prepare the study data for analysis.

What this script does
---------------------
1. Reads the original spreadsheet (kept private, never shared).
2. Optionally applies a small private file of classification corrections
   (see below), then removes every column that could identify a participant
   (names, form and sample IDs, storage box, free-text notes).
3. Keeps only the variables used in the analysis and gives them
   short English names.
4. Treats impossible zeros as missing values.
5. Saves a clean CSV in a private folder.

The original data are NOT part of this repository.
To run the notebook without them, use data/synthetic/synthetic_sample.csv.

Classification corrections
--------------------------
Four fitness classifications in the spreadsheet differ from what was used in
the published paper: three people have a 6-minute-walk distance but no
classification, and one sit-to-stand result sits on the border between two
classes. The corrections are listed in a private CSV (form number, column, old
value, new value, reason). It stays in data/private/ because it contains form
numbers, which could link back to the original records.

Usage
-----
    python src/prepare_data.py <original.xlsx> <output.csv> [corrections.csv]
"""

import sys

import numpy as np
import pandas as pd

# Columns that could identify a person. They are dropped first.
IDENTIFIER_COLUMNS = ["CAIXA", "NUM FICHA:", "NUM SWAB:", "NOME COMPLETO", "onde", "onde.1"]

# Original column name -> short English name (only what the analysis needs)
RENAME = {
    "ACTN-3": "genotype",
    "Sexo M=1; F=2": "sex",
    "IDADE": "age",
    "PESO (kg)": "weight_kg",
    "ALTURA (m)": "height_m",
    "IMC (kg/m²)": "bmi",
    "ESTADO NUTRICIONAL": "nutritional_status",
    "ESCOLARIDADE": "education",
    "QUEDA EM 12 MESES 1=SIM 2= NÃO": "fall_12m",
    "CART1 TEMP": "card1_time",
    "CART 1 ERRO": "card1_errors",
    "CART 2 TEMP": "card2_time",
    "CART 2 ERRO": "card2_errors",
    "CART 3 TEMP": "card3_time",
    "CART 3 ERRO": "card3_errors",
    "CART 4 TEMP": "card4_time",
    "CART 4 ERRO": "card4_errors",
    "FLEXÃO DE COTOVELO (reps)": "elbow_flexion_reps",
    "CLASSIFICAÇÃO_FLEX_COT": "elbow_flexion_class",
    "SENTAR  E LEVANTAR (reps)": "sit_to_stand_reps",
    "CLASSIFICAÇÃO_SENTAR_LEVANTAR": "sit_to_stand_class",
    "TUG (s.ms)": "tug_seconds",
    "CLASSIFICACAO_TUG": "tug_class",
    "CAMINHADA 6 MIN (METROS)": "walk_6min_m",
    "CLASSIFICACAO_CAMINHADA": "walk_6min_class",
    # Functional fitness index used in the thesis and in the paper
    "GRUPO IGAF - 1 (MUITO FRACO/FRACO) 2 (REGULAR) 3 (BOM/MUITO BOM).1": "gffi_group",
}

# Codes -> readable labels
SEX = {1: "Male", 2: "Female"}
EDUCATION = {1: "Never studied", 2: "1-3 years", 3: "4-8 years", 4: "9-11 years", 5: "12+ years"}
NUTRITION = {1: "Underweight", 2: "Normal weight", 3: "Overweight", 4: "Obese"}
YES_NO = {1: "Yes", 2: "No"}


def apply_corrections(raw: pd.DataFrame, corrections_path: str) -> pd.DataFrame:
    """Change single cells listed in the corrections file, checking each one first."""
    raw = raw.copy()
    raw.columns = [c.strip() for c in raw.columns]
    form = raw["NUM FICHA:"].astype(str).str.strip()
    fixes = pd.read_csv(corrections_path, dtype=str, keep_default_na=False)
    for fix in fixes.itertuples():
        rows = raw.index[form == fix.num_ficha]
        assert len(rows) == 1, f"form {fix.num_ficha} matches {len(rows)} rows"
        current = raw.loc[rows[0], fix.column]
        expected = np.nan if fix.old_value == "" else float(fix.old_value)
        assert (pd.isna(current) and pd.isna(expected)) or current == expected, (fix.num_ficha, current)
        raw.loc[rows[0], fix.column] = float(fix.new_value)
    print(f"Applied {len(fixes)} classification corrections")
    return raw


def prepare(raw_path: str, corrections_path: str | None = None) -> pd.DataFrame:
    raw = pd.read_excel(raw_path, sheet_name="PLANILHA SPSS")
    if corrections_path:
        raw = apply_corrections(raw, corrections_path)

    # 1. Drop identifiers before doing anything else
    raw.columns = [c.strip() for c in raw.columns]
    raw = raw.drop(columns=[c.strip() for c in IDENTIFIER_COLUMNS])

    # 2. Clean column names (the original has extra spaces) and keep what we need
    raw.columns = [c.strip() for c in raw.columns]
    df = raw[list(RENAME)].rename(columns=RENAME)

    # 3. Readable labels for categorical variables
    df["sex"] = df["sex"].map(SEX)
    df["education"] = df["education"].map(EDUCATION)
    df["nutritional_status"] = df["nutritional_status"].map(NUTRITION)
    df["fall_12m"] = df["fall_12m"].map(YES_NO)

    # 4. A value of 0 in these measurements is impossible: it means "not measured"
    for col in ["weight_kg", "height_m", "bmi"]:
        df.loc[df[col] == 0, col] = np.nan

    return df


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        sys.exit(__doc__)
    clean = prepare(sys.argv[1], sys.argv[3] if len(sys.argv) == 4 else None)
    clean.to_csv(sys.argv[2], index=False)
    print(f"Saved {len(clean)} rows and {clean.shape[1]} columns to {sys.argv[2]}")
