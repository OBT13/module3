# Achievement tracker using sets (union, intersection, difference)
print("=== Achievement Tracker System ===")

players_data = {
    'alice': [
        'first_blood', 'pixel_perfect', 'speed_runner',
        'first_blood', 'first_blood'
        ],
    'bob': [
        'level_master', 'boss_hunter', 'treasure_seeker',
        'level_master', 'level_master'
        ],
    'charlie': ['treasure_seeker', 'boss_hunter', 'combo_king', 'first_blood',
                'boss_hunter', 'first_blood', 'boss_hunter', 'first_blood'],
    'diana': ['first_blood', 'combo_king', 'level_master', 'treasure_seeker',
              'speed_runner', 'combo_king', 'combo_king', 'level_master'],
    'eve': ['level_master', 'treasure_seeker', 'first_blood',
            'treasure_seeker', 'first_blood', 'treasure_seeker'],
    'frank': ['explorer', 'boss_hunter', 'first_blood',
              'explorer', 'first_blood', 'boss_hunter']
}


alice_achievements = set(players_data["alice"])
bob_achievements = set(players_data["bob"])
charlie_achievements = set(players_data["charlie"])

print(f"Player alice achievements: {alice_achievements}")
print(f"Player bob achievements: {bob_achievements}")
print(f"Player charlie achievements: {charlie_achievements}")

print("\n=== Achievement Analytics ===")

# Union
all_achievements = (
    alice_achievements
    .union(bob_achievements)
    .union(charlie_achievements)
)
print(f"All unique achievements: {all_achievements}")
print(f"Total unique achievements: {len(all_achievements)}")

# Intersection
common_achievements = (
    alice_achievements
    .intersection(bob_achievements)
    .intersection(charlie_achievements)
)
print(f"Common to all players: {common_achievements}")

# Rare (owned by only one player)
players_sets = [alice_achievements, bob_achievements, charlie_achievements]
rare_achievements = {
    ach for ach in all_achievements
    if sum(ach in s for s in players_sets) == 1
}
print(f"Rare achievements (1 player): {rare_achievements}")

# Difference
print(f"Alice vs Bob common: "
      f"{alice_achievements.intersection(bob_achievements)}")
print(f"Alice unique: {alice_achievements.difference(bob_achievements)}")
print(f"Bob unique: {bob_achievements.difference(alice_achievements)}")
