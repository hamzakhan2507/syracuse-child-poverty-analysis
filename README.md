# Understanding Child Poverty in Syracuse

This repository contains a Python and GIS analysis project completed by Hamza Khan and Eunhae Uhm for PAI 724: Data-driven Decision Making.

The project examines child poverty in Syracuse, New York, using Census poverty tables and Syracuse census tract geography. It compares child poverty, adult poverty, gender differences in child poverty, and poverty patterns by educational attainment.

## Project question

How is child poverty distributed across Syracuse census tracts, and how does it differ from adult poverty and education-related poverty patterns?

## Why this matters

Syracuse has been identified as one of the large U.S. cities with especially high child poverty. The project treats child poverty as a distinct policy challenge rather than simply a subset of general poverty.

The analysis asks whether areas with high adult poverty are the same as areas with high child poverty, and whether interventions should be targeted differently for children.

## Data sources

The project uses:

1. Syracuse Census Tracts 2020 geography from Open Data Syracuse.
2. U.S. Census Bureau ACS table B17001, poverty status in the past 12 months by sex and age.
3. U.S. Census Bureau ACS table B17003, poverty status in the past 12 months by sex and educational attainment.
4. A Syracuse.com article reporting Syracuse's ranking on child poverty among large U.S. cities.

## Methods

The workflow uses Python and GeoPandas to:

1. Load ACS poverty data by age, sex, and census tract.
2. Load Syracuse census tract boundary files.
3. Extract census tract identifiers from Census table labels.
4. Merge poverty data with Syracuse tract geometry.
5. Calculate male child poverty, female child poverty, total child poverty, and adult poverty.
6. Compare child poverty with adult poverty.
7. Analyze poverty by educational attainment.
8. Generate choropleth maps and scatterplots for policy interpretation.

## Key findings

1. Child poverty and adult poverty do not always concentrate in the same census tracts.
2. More girls than boys were below the poverty line in the analyzed data: 8,140 female children compared with 7,681 male children.
3. Census Tract 54 had the highest concentration of both male and female child poverty and was identified as a starting point for targeted intervention.
4. People with less than a high school education below poverty were far more numerous than people with a bachelor's degree or higher below poverty: 6,895 compared with 2,128.
5. Poverty among people with a bachelor's degree or higher appeared more concentrated around the school district area.

## Policy relevance

The project argues that child poverty requires specialized interventions rather than relying only on broad adult-poverty strategies. Recommended interventions include targeted pilots in high-child-poverty tracts, education support, nutrition support, mental health services, and continuous monitoring of poverty data.

## Repository structure

```text
README.md
requirements.txt
src/
  child_poverty_analysis.py
notebooks/
  FinalProject_Syracuse_Hamza_Eunhae.ipynb
data/
  raw/
    data.csv
    education.csv
    Census_Tracts_in_Syracuse_NY_2020/
docs/
  Child_Poverty_in_Syracuse.pptx
  project_summary.md
outputs/
  figures/
  tables/
```

## How to run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python src/child_poverty_analysis.py
```

The script writes generated figures to:

```text
outputs/figures/
```

and summary tables to:

```text
outputs/tables/
```

## Limitations

This project is an exploratory spatial analysis. It identifies patterns across census tracts, but it does not prove causation.

The project uses tract-level ACS estimates, so results should be interpreted carefully because tract-level estimates can include uncertainty and may not capture household-level dynamics.

## Authors

Hamza Khan and Eunhae Uhm
