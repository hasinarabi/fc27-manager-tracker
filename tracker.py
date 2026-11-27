import csv

players = []

# 1. Read the squad data from squad.csv
with open("squad.csv", mode="r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["age"] = int(row["age"])
        row["ovr"] = int(row["ovr"])
        row["pot"] = int(row["pot"])
        players.append(row)

# 2. Calculate basic squad stats
total_players = len(players)
avg_age = sum(p["age"] for p in players) / total_players
avg_ovr = sum(p["ovr"] for p in players) / total_players
top_prospect = max(players, key=lambda p: p["pot"])

# 3. Print a clean summary
print("=== FC 27 SQUAD REPORT ===")
print(f"Total Players: {total_players}")
print(f"Average Age:   {avg_age:.1f}")
print(f"Average OVR:   {avg_ovr:.1f}")
print(f"Top Prospect:  {top_prospect['name']} ({top_prospect['pot']} POT)\n")

# 4. Print a ready-to-paste Markdown table
print("| Pos | Player | Age | OVR | POT | Role |")
print("|---|---|---|---|---|---|")
for p in players:
    print(f"| {p['pos']} | {p['name']} | {p['age']} | {p['ovr']} | {p['pot']} | {p['role']} |")
