import csv

STARTING_BUDGET = 250.0  # Replace with your season's starting budget (in $M)
CLUB_NAME = "FC Barcelona — Manager Career"

# --- 1. Read Squad Data ---
players = []
with open("squad.csv", mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["ovr"] = int(row["ovr"])
        players.append(row)

# --- 2. Read Transfer Data ---
transfers = []
with open("transfers.csv", mode="r", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        row["fee"] = float(row["fee"])
        transfers.append(row)

# --- 3. Calculate Squad Stats ---
total_players = len(players)
avg_ovr = sum(p["ovr"] for p in players) / total_players
highest_rated = max(players, key=lambda p: p["ovr"])
crucial_count = sum(1 for p in players if p["role"] == "Crucial")

# --- 4. Calculate Transfer & Budget Stats ---
total_spent = sum(t["fee"] for t in transfers if t["type"] == "IN")
total_received = sum(t["fee"] for t in transfers if t["type"] == "OUT")
net_spend = total_spent - total_received
remaining_budget = STARTING_BUDGET - net_spend

# --- 5. Build Markdown Rows ---
squad_rows = ["| No. | Pos | Player | OVR | Role |", "|---|---|---|---|---|"]
for p in players:
    squad_rows.append(
        f"| {p['no']} | {p['pos']} | {p['name']} | {p['ovr']} | {p['role']} |"
    )
squad_table = "\n".join(squad_rows)

if transfers:
    transfer_rows = ["| Date | Type | Player | Pos | Club | Fee |", "|---|---|---|---|---|---|"]
    for t in transfers:
        transfer_rows.append(
            f"| {t['date']} | {t['type']} | {t['player']} | {t['pos']} | {t['club']} | ${t['fee']:.1f}M |"
        )
    transfer_table = "\n".join(transfer_rows)
else:
    transfer_table = "_No transfers logged yet._"

# --- 6. Assemble Full README Content ---
readme_content = f"""# {CLUB_NAME}

Auto-updated squad depth, transfer log, and budget tracker powered by `squad.csv`, `transfers.csv`, and `tracker.py`.

## Squad Overview
- **Total Players:** {total_players}
- **Average OVR:** {avg_ovr:.1f}
- **Highest Rated:** {highest_rated['name']} ({highest_rated['ovr']} OVR)
- **Crucial Role Players:** {crucial_count}

## Transfer & Budget Summary
- **Starting Budget:** ${STARTING_BUDGET:.1f}M
- **Total Spent:** ${total_spent:.1f}M
- **Total Received:** ${total_received:.1f}M
- **Net Spend:** ${net_spend:.1f}M
- **Remaining Budget:** ${remaining_budget:.1f}M

## First-Team Squad
{squad_table}

## Transfer Log
{transfer_table}
"""

# --- 7. Write Directly to README.md ---
with open("README.md", mode="w", encoding="utf-8") as file:
    file.write(readme_content)

print("README.md has been updated successfully.")
