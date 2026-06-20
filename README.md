# Genetic Inflammatory Index (GII)

A Python implementation of the **Genetic Inflammatory Index (GII)** framework proposed for quantifying constitutional inflammatory architecture based on Prakriti-based phenotypic stratification to predict susceptibility to inflammaging.

## Overview

Inflammaging is characterized by chronic low-grade inflammation associated with pathological aging and exhibits substantial interindividual variability. The Genetic Inflammatory Index (GII) was developed as a mathematical framework for quantifying an individual's baseline inflammatory tone.

The GII is motivated by three hypotheses:

* Individuals possess distinct constitutional inflammatory architectures.
* Prakriti (Ayurvedic constitutional phenotype) may serve as a phenotypic biomarker of baseline genetic inflammatory tone.
* Interindividual variability in inflammaging susceptibility arises from differences in both genetic and epigenetic components.

The framework represents constitutional inflammatory architecture as a normalized vector

```math
\hat{P}=(V_s,P_s,K_s)
```

where

* (V_s) = normalized Vata score
* (P_s) = normalized Pitta score
* (K_s) = normalized Kapha score

The reference balanced constitution (Sama Prakriti) is defined as

```math
\hat{S}=\frac{1}{\sqrt{3}}(1,1,1)
```

The GII consists of two quantities:

### Angular deviation

```math
\theta=\cos^{-1}(\hat{P}\cdot \hat{S})
```

which quantifies deviation from constitutional equilibrium.

### Inflammatory drift

The drift vector is

```math
D=\hat{P}-\hat{P}_{proj}
```

where

```math
\hat{P}_{proj}=(\hat{P}\cdot\hat{S})\hat{S}
```

The inflammatory asymmetry parameter is

```math
\mathrm{GII} =e_V+e_P-e_K
```



---

## Features

The implementation performs:

* Normalization of raw Prakriti scores;
* Computation of angular deviation;
* Projection onto the Sama axis;
* Calculation of inflammatory drift;
* Determination of GII sign;
* Demonstration on representative constitutional archetypes.

---

## Example

Input:

```python
P_raw=(9,4,2)
```

Output:

```python
theta = 31.8
GII = 0.428
sign = '+'
```

Interpretation:

* Positive GII corresponds to a relatively pro-inflammatory constitutional tendency.
* Negative GII corresponds to a relatively anti-inflammatory constitutional tendency.
* Zero GII corresponds to constitutional equilibrium.

---

## Running the Code

Install dependencies:

```bash
pip install numpy
```

Run:

```bash
python GII.py
```

---

## Example Constitutions Included

The repository currently evaluates:

* Sama
* Vata dominant
* Pitta dominant
* Kapha dominant

## Associated Manuscript

This implementation accompanies the conceptual framework proposed in:

Neha Bera et al.

Predicting Susceptibility to Inflammaging using a Genetic Inflammatory Index (GII) Through Prakriti-Based Phenotypic Stratification

(Manuscript under review in Frontiers in Immunology)

## Obtaining a Prakriti Vector

A sample Prakriti assessment questionnaire is available at:

https://baswanth-oruganti.github.io/questionnaire.html

The questionnaire returns percentage scores corresponding to Vata, Pitta, and Kapha dominance. These percentages may be used directly as the raw constitutional vector

P_raw = (V, P, K)

For example, if the questionnaire returns

Vata  = 52%
Pitta = 31%
Kapha = 17%

then the GII can be computed as

```python
P_raw = (52, 31, 17)

theta, delta_D, gii, P_hat = compute_gii(P_raw)

print(gii)
```

The implementation internally normalizes the vector, computes its angular deviation from the Sama reference constitution, evaluates the inflammatory drift parameter ΔD, and assigns the sign of the Genetic Inflammatory Index (GII).


**Note:** The questionnaire is intended as a simple demonstration tool for estimating constitutional vectors. It does not necessarily adhere strictly to the standardized Prakriti Assessment tools. The proposed correspondence between questionnaire-derived Prakriti and underlying genetic inflammatory architecture remains a hypothesis requiring validation in Prakriti-stratified cohort studies.


Additional SNP-weighted implementations and cohort validation studies may be incorporated in future versions.

## Disclaimer

This software is intended solely for research and educational purposes and is not intended for clinical diagnosis or medical decision-making.

---



