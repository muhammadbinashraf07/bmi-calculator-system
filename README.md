# BMI Calculator System

A Python-based command-line Body Mass Index (BMI) calculator and health-category screening tool built for **ADS 100: Computational Thinking and Problem Solving** at **Green University of Bangladesh**.

## Features
- Accepts user weight (kg) and height (m) as floating-point inputs
- Guards against non-positive height values (`height_m <= 0`)
- Computes BMI using $\text{BMI} = \frac{\text{weight}}{\text{height}^2}$ and formats output to two decimal places
- Classifies results into standard WHO-aligned tiers:
  - **Underweight:** `< 18.5`
  - **Normal weight:** `18.5 – 24.9`
  - **Overweight:** `25.0 – 29.9`
  - **Obesity:** `>= 30.0`

## Repository Contents
- `bmi_calculator.py` — CLI implementation
- `docs/ADS_100_Report.pdf` — Course project report (Summer 2026, Section 260 D2)
- `docs/BMI_Calculator_System_Development.pptx` — Project presentation slides

## How to Run
```bash
python bmi_calculator.py