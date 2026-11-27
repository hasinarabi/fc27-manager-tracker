import csv

STARTING_BUDGET = 120.0  # Set your season's starting transfer budget (in €M)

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

# --- 5. Print Summary Report ---
print("=== FC 27 MANAGER REPORT ===")
print(f"Total Players:    {total_players}")
print(f"Average Age:      {avg_age:.1f}")
print(f"Average OVR:      {avg_ovr:.1f}")
print(f"Top Prospect:     {top_prospect['name']} ({top_prospect['pot']} POT)\n")

print("=== TRANSFER & BUDGET SUMMARY ===")
print(f"Starting Budget:  €{STARTING_BUDGET:.1f}M")
print(f"Total Spent:      €{total_spent:.1f}M")
print(f"Total Received:   €{total_received:.1f}M")
print(f"Net Spend:        €{net_spend:.1f}M")
print(f"Remaining Budget: €{remaining_budget:.1f}M\n")

# --- 6. Print Markdown Tables ---
print("### First-Team Squad")
print("| Pos | Player | Age | OVR | POT | Role |")
print("|---|---|---|---|---|---|")
for p in players:
    print(f"| {p['pos']} | {p['name']} | {p['age']} | {p['ovr']} | {p['pot']} | {p['role']} |")

print("\n### Transfer Log")
print("| Type | Player | Pos | Club | Fee |")
print("|---|---|---|---|---|")
for t in transfers:
    print(f"| {t['type']} | {t['player']} | {t['pos']} | {t['club']} | €{t['fee']:.1f}M |")
