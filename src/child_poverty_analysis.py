"""
Child poverty analysis for Syracuse, New York.

Project: Understanding Child Poverty in Syracuse
Authors: Hamza Khan and Eunhae Uhm

This script reproduces the core Python/GIS workflow from the PAI 724 final project.
It loads Census poverty data, joins it to Syracuse census tract geometry, creates
derived poverty indicators, and exports figures and summary tables.
"""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd


DATA_DIR = Path("data/raw")
SHAPEFILE = DATA_DIR / "Census_Tracts_in_Syracuse_NY_2020" / "Census_Tracts_in_Syracuse_NY_2020.shp"
POVERTY_FILE = DATA_DIR / "data.csv"
EDUCATION_FILE = DATA_DIR / "education.csv"

FIGURE_DIR = Path("outputs/figures")
TABLE_DIR = Path("outputs/tables")


CHILD_MALE_COLUMNS = [
    "Under 5 years",
    "5 years",
    "6 to 11 years",
    "12 to 14 years",
    "15 years",
    "16 and 17 years",
]

CHILD_FEMALE_COLUMNS = [
    "Under 5 years.1",
    "5 years.1",
    "6 to 11 years.1",
    "12 to 14 years.1",
    "15 years.1",
    "16 and 17 years.1",
]

ADULT_MALE_COLUMNS = [
    "18 to 24 years",
    "25 to 34 years",
    "35 to 44 years",
    "45 to 54 years",
    "55 to 64 years",
    "65 to 74 years",
    "75 years and over",
]

ADULT_FEMALE_COLUMNS = [
    "18 to 24 years.1",
    "25 to 34 years.1",
    "35 to 44 years.1",
    "45 to 54 years.1",
    "55 to 64 years.1",
    "65 to 74 years.1",
    "75 years and over.1",
]


def clean_numeric_columns(df):
    """Convert numeric-looking columns to numeric values."""
    df = df.copy()
    for column in df.columns:
        if column == "Label (Grouping)":
            continue
        cleaned = df[column].astype(str).str.replace(",", "", regex=False)
        df[column] = pd.to_numeric(cleaned, errors="ignore")
    return df


def extract_census_tract(df):
    """Extract tract number from the Census table label."""
    df = df.copy()
    df["Census Tract"] = df["Label (Grouping)"].str.split(",", expand=True)[0]
    df["Census"] = df["Census Tract"].str.split(" ", expand=True)[2]
    return df


def load_inputs():
    """Load poverty, education, and geography files."""
    poverty = pd.read_csv(POVERTY_FILE)
    education = pd.read_csv(EDUCATION_FILE)
    tracts = gpd.read_file(SHAPEFILE)

    poverty = extract_census_tract(clean_numeric_columns(poverty))
    education = extract_census_tract(clean_numeric_columns(education))

    return poverty, education, tracts


def add_poverty_indicators(gdf):
    """Create child and adult poverty indicators by sex and age group."""
    gdf = gdf.copy()

    gdf["Male_Child_Poverty"] = gdf[CHILD_MALE_COLUMNS].sum(axis=1)
    gdf["Female_Child_Poverty"] = gdf[CHILD_FEMALE_COLUMNS].sum(axis=1)
    gdf["Child_Poverty"] = gdf["Male_Child_Poverty"] + gdf["Female_Child_Poverty"]

    gdf["Male_Adult_Poverty"] = gdf[ADULT_MALE_COLUMNS].sum(axis=1)
    gdf["Female_Adult_Poverty"] = gdf[ADULT_FEMALE_COLUMNS].sum(axis=1)
    gdf["Adult_Poverty"] = gdf["Male_Adult_Poverty"] + gdf["Female_Adult_Poverty"]

    return gdf


def merge_with_geography(tracts, data):
    """Merge tabular Census data with tract geometry."""
    return tracts.merge(data, left_on="NAME20", right_on="Census", how="left")


def save_choropleth(gdf, column, title, file_name, cmap="Reds"):
    """Save a choropleth map for a selected variable."""
    fig, ax = plt.subplots(figsize=(10, 6))
    gdf.plot(column=column, ax=ax, legend=True, cmap=cmap, edgecolor="black", linewidth=0.2)
    ax.set_title(title)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / file_name, dpi=200)
    plt.close(fig)


def save_scatter(x, y, title, xlabel, ylabel, file_name):
    """Save a scatterplot."""
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.scatter(x, y)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.tight_layout()
    fig.savefig(FIGURE_DIR / file_name, dpi=200)
    plt.close(fig)


def run_analysis():
    """Run the full analysis workflow."""
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)

    poverty, education, tracts = load_inputs()

    poverty_gdf = merge_with_geography(tracts, poverty)
    poverty_gdf = add_poverty_indicators(poverty_gdf)

    education_gdf = merge_with_geography(tracts, education)

    education_gdf["Less_than_High_School_Below_Poverty"] = (
        education_gdf["Total:!!Income in the past 12 months below poverty level:!!Male:!!Less than high school graduate"]
        + education_gdf["Total:!!Income in the past 12 months below poverty level:!!Female:!!Less than high school graduate"]
    )

    education_gdf["Bachelors_or_Higher_Below_Poverty"] = (
        education_gdf["Total:!!Income in the past 12 months below poverty level:!!Male:!!Bachelor's degree or higher"]
        + education_gdf["Total:!!Income in the past 12 months below poverty level:!!Female:!!Bachelor's degree or higher"]
    )

    poverty_summary = poverty_gdf[
        [
            "NAME20",
            "Male_Child_Poverty",
            "Female_Child_Poverty",
            "Child_Poverty",
            "Male_Adult_Poverty",
            "Female_Adult_Poverty",
            "Adult_Poverty",
        ]
    ].copy()

    education_summary = education_gdf[
        [
            "NAME20",
            "Less_than_High_School_Below_Poverty",
            "Bachelors_or_Higher_Below_Poverty",
        ]
    ].copy()

    poverty_summary.to_csv(TABLE_DIR / "poverty_summary_by_tract.csv", index=False)
    education_summary.to_csv(TABLE_DIR / "education_poverty_summary_by_tract.csv", index=False)

    save_choropleth(
        poverty_gdf,
        "Child_Poverty",
        "Child Poverty in Syracuse",
        "child_poverty_by_tract.png",
    )

    save_choropleth(
        poverty_gdf,
        "Female_Child_Poverty",
        "Female Child Poverty in Syracuse",
        "female_child_poverty_by_tract.png",
    )

    save_choropleth(
        poverty_gdf,
        "Male_Child_Poverty",
        "Male Child Poverty in Syracuse",
        "male_child_poverty_by_tract.png",
    )

    save_choropleth(
        poverty_gdf,
        "Adult_Poverty",
        "Adult Poverty in Syracuse",
        "adult_poverty_by_tract.png",
    )

    save_choropleth(
        education_gdf,
        "Less_than_High_School_Below_Poverty",
        "Below Poverty with Less Than High School Education",
        "less_than_high_school_below_poverty_by_tract.png",
        cmap="Blues",
    )

    save_choropleth(
        education_gdf,
        "Bachelors_or_Higher_Below_Poverty",
        "Below Poverty with Bachelor's Degree or Higher",
        "bachelors_or_higher_below_poverty_by_tract.png",
        cmap="Blues",
    )

    save_scatter(
        poverty_gdf["Child_Poverty"],
        poverty_gdf["Adult_Poverty"],
        "Relationship Between Child Poverty and Adult Poverty",
        "Children below poverty",
        "Adults below poverty",
        "child_vs_adult_poverty.png",
    )

    print("Analysis complete.")
    print(f"Male child poverty total: {poverty_gdf['Male_Child_Poverty'].sum():,.0f}")
    print(f"Female child poverty total: {poverty_gdf['Female_Child_Poverty'].sum():,.0f}")
    print(f"Less than high school below poverty total: {education_gdf['Less_than_High_School_Below_Poverty'].sum():,.0f}")
    print(f"Bachelor's degree or higher below poverty total: {education_gdf['Bachelors_or_Higher_Below_Poverty'].sum():,.0f}")


if __name__ == "__main__":
    run_analysis()
