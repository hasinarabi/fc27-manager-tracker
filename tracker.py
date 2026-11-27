import csv

STARTING_BUDGET = 120.0  # Set your season's starting transfer budget (in €M)
CLUB_NAME = "FC 27 Career Save"

# --- 1. Read Squad Data ---
players = []
with open("squad.csv", mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["age"] = int(row["age"])
        row["ovr"] = int(row["ovr"])
        row["pot"] = int(row["pot"])
        players.append(row)

# --- 2. Read Transfer Data ---
transfers = []
with open("transfers.csv", mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["fee"] = float(row["fee"])
        transfers.append(row)

# --- 3. Calculate Squad Stats ---
total_players = len(players)
avg_age = sum(p["age"] for p in players) / total_players
avg_ovr = sum(p["ovr"] for p in players) / total_players
top_prospect = max(players, key=lambda p: p["pot"])

# --- 4. Calculate Transfer & Budget Stats ---
total_spent = sum(t["fee"] for t in transfers if t["type"] == "IN")
total_received = sum(t["fee"] for t in transfers if t["type"] == "OUT")
net_spend = total_spent - total_received
remaining_budget = STARTING_BUDGET - net_spend

# --- 5. Build Markdown Rows ---
squad_rows = ["| Pos | Player | Age | OVR | POT | Role |", "|---|---|---|---|---|---|"]
for p in players:
    squad_rows.append(
        f"| {p['pos']} | {p['name']} | {p['age']} | {p['ovr']} | {p['pot']} | {p['role']} |"
    )
squad_table = "\n".join(squad_rows)

if transfers:
    transfer_rows = ["| Type | Player | Pos | Club | Fee |", "|---|---|---|---|---|"]
    for t in transfers:
        transfer_rows.append(
            f"| {t['type']} | {t['player']} | {t['pos']} | {t['club']} | €{t['fee']:.1f}M |"
        )
    transfer_table = "\n".join(transfer_rows)
else:
    transfer_table = "_No transfers logged yet._"

# --- 6. Assemble Full README Content ---
readme_content = f"""# {CLUB_NAME}

Auto-updated squad depth, transfer log, and budget tracker powered by `squad.csv`, `transfers.csv`, and `tracker.py`.

## Squad Overview
- **Total Players:** {total_players}
- **Average Age:** {avg_age:.1f}
- **Average OVR:** {avg_ovr:.1f}
- **Top Prospect:** {top_prospect['name']} ({top_prospect['pot']} POT)

## Transfer & Budget Summary
- **Starting Budget:** €{STARTING_BUDGET:.1f}M
- **Total Spent:** €{total_spent:.1f}M
- **Total Received:** €{total_received:.1f}M
- **Net Spend:** €{net_spend:.1f}M
- **Remaining Budget:** €{remaining_budget:.1f}M

## First-Team Squad
{squad_table}

## Transfer Log
{transfer_table}
"""

# --- 7. Write Directly to README.md ---
with open("README.md", mode="w", encoding="utf-8") as file:
    file.write(readme_content)

print("README.md has been updated successfully.")
