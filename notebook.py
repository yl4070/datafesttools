# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "marimo>=0.21.1",
#     "requests==2.32.5",
# ]
# ///

import marimo

__generated_with = "0.21.1"
app = marimo.App(
    width="medium",
    css_file="/usr/local/_marimo/custom.css",
    auto_download=["html"],
)


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    fileid = '1VGsjIAWism9v2n2fnvFkBWRuTw-J2vwvL4glUYo7aPI'
    url = f"https://docs.google.com/spreadsheets/d/{fileid}/export?format=csv"
    return (url,)


@app.cell
def _(mo):
    button = mo.ui.run_button("success", label = "Refresh")
    button
    return (button,)


@app.cell
def _(button, mo, pl, url):
    df1 = pl.read_csv(url)
    mo.stop(not button.value)
    return (df1,)


@app.cell
def _():
    import polars as pl
    import random
    import numpy as np

    return np, pl, random


@app.cell
def _(np, pl, random):
    names = [
        "Emrick", "Liam", "Noah", "Olivia", "William", "Ava", "James", "Sophia",
        "Benjamin", "Isabella", "Lucas", "Mia", "Henry", "Charlotte",
        "Alexander", "Amelia", "Elijah", "Harper", "Daniel", "Evelyn",
        "Michael", "Abigail", "Matthew", "Elizabeth", "Joseph", "Sofia"
    ]

    # Generate year levels (1 to 5)
    year_levels = np.random.randint(1, 6, size=26).tolist()

    # Generate majors (5 options)
    majors = [
        "Computer Science", "Mathematics", "Physics",
        "Engineering", "Biology"
    ]
    major_choices = random.choices(majors, k=26)

    # Generate emails
    emails = [f"{name[0].lower()}{random.randint(100, 999)}@ggt.edu" for name in names]

    # Create a pandas DataFrame
    df = pl.DataFrame({
        "What's your name?": names,
        "Which year are you currently in?": year_levels,
        "Please enter your email.": emails,
        "Which of the following best describes your majors?": major_choices
    })
    return


@app.cell
def _(pl):
    def create_balanced_teams(df):
        # Sort by year to facilitate balancing mean year levels
        # Secondary sort by major helps spread different majors across teams
        df_sorted = df.sort([
            "Which year are you currently in?", 
            "Which of the following best describes your majors?"
        ])
    
        n = len(df_sorted)

        if n <= 4:
            return df.with_columns(pl.Series("Team ID", [1 for _ in range(n)]))
        
        num_teams = n // 3  # Target size is 3
    
        team_assignments = []
        for i in range(n):
            round_idx = i // num_teams
            pos_in_round = i % num_teams
        
            # Use Snake Pattern for the first 3 rounds to balance means
            if round_idx < 3:
                if round_idx % 2 == 0:
                    team_assignments.append(pos_in_round)
                else:
                    team_assignments.append(num_teams - 1 - pos_in_round)
            else:
                # For leftovers (4th members), assign to Team 0, then 1...
                # This ensures teams starting with lower year students get the 4th person
                team_assignments.append(pos_in_round)
            
        # Add the Team ID to the dataframe
        return df_sorted.with_columns(pl.Series("Team ID", team_assignments))



    return (create_balanced_teams,)


@app.cell
def _(create_balanced_teams, df1):
    # Execute grouping
    df_final = create_balanced_teams(df1)
    return (df_final,)


@app.cell
def _(df_final, pl):
    df_final.select(  
        pl.col("Team ID"), 
        pl.col("What's your name?").alias("Name"),
        pl.col("Please enter your email.").alias("Email"),
        pl.col("Which year are you currently in?")
    ).sort(pl.col("Team ID"))
    return


if __name__ == "__main__":
    app.run()
