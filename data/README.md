# Data

## Privacy

The real study data are confidential and are **not** in this repository. This folder has only `synthetic/synthetic_sample.csv`: a fake dataset with the same columns and similar statistical properties. No row corresponds to a real person.

The preparation script can also apply a short private file of classification corrections (form number, column, old value, new value). That file stays outside the repository because form numbers could link back to the original records.

## Data dictionary

| Column | Description |
|---|---|
| `genotype` | ACTN3 R577X genotype: RR, RX or XX |
| `sex` | Male / Female |
| `education` | Years of study: Never studied, 1-3, 4-8, 9-11, 12+ |
| `nutritional_status` | From BMI: Underweight, Normal weight, Overweight, Obese |
| `fall_12m` | Fell in the last 12 months: Yes / No |
| `age` | Age in years |
| `bmi` | Body mass index (kg/m²) |
| `card1_time` … `card4_time` | Stroop test: time on each card (seconds). Card 3 is the interference card |
| `card1_errors` … `card4_errors` | Stroop test: errors on each card |
| `elbow_flexion_reps` | Elbow flexion test: repetitions in 30 s (upper-body strength) |
| `sit_to_stand_reps` | Chair sit-to-stand test: repetitions in 30 s (lower-body strength) |
| `tug_seconds` | Timed Up and Go (seconds; lower is better) |
| `walk_6min_m` | 6-minute walk distance (meters; aerobic capacity) |
| `*_class` | Senior Fitness Test classification, 1 (very weak) to 5 (very good) |
| `gffi_group` | General functional fitness index: 1 very weak/weak, 2 regular, 3 good/very good |
