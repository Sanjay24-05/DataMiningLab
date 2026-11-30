"""Export the European Soccer Database (database.sqlite) into the CSVs in csv/.

Usage: python scripts/sqlite_to_csv.py path/to/database.sqlite
"""
import os
import sqlite3
import sys

import pandas as pd

db = sys.argv[1] if len(sys.argv) > 1 else "database.sqlite"
out = os.path.join(os.path.dirname(__file__), "..", "csv")
os.makedirs(out, exist_ok=True)
con = sqlite3.connect(db)

# Match: keep teams, goals, lineups and Bet365 odds (drop raw XML / player position columns)
keep = (["id", "country_id", "league_id", "season", "stage", "date", "match_api_id",
         "home_team_api_id", "away_team_api_id", "home_team_goal", "away_team_goal"]
        + [f"home_player_{i}" for i in range(1, 12)]
        + [f"away_player_{i}" for i in range(1, 12)]
        + ["B365H", "B365D", "B365A"])
m = pd.read_sql("SELECT " + ",".join(keep) + " FROM Match", con)
m["date"] = m["date"].str[:10]
m.to_csv(os.path.join(out, "matches.csv"), index=False)

for table, name in [("Team", "teams"), ("Team_Attributes", "team_attributes"),
                    ("Player", "players"), ("Player_Attributes", "player_attributes"),
                    ("League", "leagues"), ("Country", "countries")]:
    d = pd.read_sql(f"SELECT * FROM {table}", con)
    for c in ("date", "birthday"):
        if c in d:
            d[c] = d[c].str[:10]
    fname = f"{name}.csv.gz" if name == "player_attributes" else f"{name}.csv"
    d.to_csv(os.path.join(out, fname), index=False)

con.close()
print("CSVs written to", os.path.abspath(out))
