print("=== Game Analytics Dashboard ===\n")

# Data
players = ["alice", "bob", "charlie", "diana"]

scores = {
    "alice": 2300,
    "bob": 1800,
    "charlie": 2150,
    "diana": 1500
}

achievements = {
    "alice": {"first_kill", "level_10", "boss_slayer"},
    "bob": {"first_kill", "level_5"},
    "charlie": {"level_10", "treasure_hunter", "boss_slayer"},
    "diana": {"first_kill"}
}

# === List Comprehensions ===
print("=== List Comprehension Examples ===")

high_scorers = [p for p in players if scores[p] > 2000]
print(f"High scorers (>2000): {high_scorers}")

doubled_scores = [scores[p] * 2 for p in players]
print(f"Scores doubled: {doubled_scores}")

active_players = [p for p in players if p in achievements]
print(f"Active players: {active_players}")

# === Dict Comprehensions ===
print("\n=== Dict Comprehension Examples ===")

player_scores = {p: scores[p] for p in players}
print(f"Player scores: {player_scores}")

score_categories = {
    "high": len([s for s in scores.values() if s >= 2000]),
    "medium": len([s for s in scores.values() if 1500 <= s < 2000]),
    "low": len([s for s in scores.values() if s < 1500])
}
print(f"Score categories: {score_categories}")

achievement_counts = {p: len(a) for p, a in achievements.items()}
print(f"Achievement counts: {achievement_counts}")

# === Set Comprehensions ===
print("\n=== Set Comprehension Examples ===")

unique_players = {p for p in players}
print(f"Unique players: {unique_players}")

unique_achievements = {
    ach for achs in achievements.values() for ach in achs
}
print(f"Unique achievements: {unique_achievements}")

# === Combined Analysis ===
print("\n=== Combined Analysis ===")

total_players = len(players)
average_score = sum(scores.values()) / len(scores)

# top_player = max(scores, key=scores.get)
top_player = max(players, key=lambda p: (scores[p], achievement_counts[p]))

print(f"Total players: {total_players}")
print(f"Total unique achievements: {len(unique_achievements)}")
print(f"Average score: {average_score}")
print(f"Top performer: {top_player} ({scores[top_player]} points, "
      f"{achievement_counts[top_player]} achievements)")
