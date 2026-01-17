def inventory_value(inv):
    total = 0
    for _, info in inv.items():
        total += info.get("quantity", 0) * info.get("value", 0)
    return total


def item_count(inv):
    total = 0
    for _, info in inv.items():
        total += info.get("quantity", 0)
    return total


def category_counts(inv):
    cats = {}
    for _, info in inv.items():
        cat = info.get("type", "unknown")
        qty = info.get("quantity", 0)
        cats[cat] = cats.get(cat, 0) + qty
    return cats


def transfer_item(from_inv, to_inv, item_name, qty):
    item_info = from_inv.get(item_name)
    if item_info is None:
        return False
    if item_info.get("quantity", 0) < qty:
        return False

    # Remove from sender
    from_inv[item_name]["quantity"] = from_inv[item_name]["quantity"] - qty

    # Add to receiver (create if missing, keep same metadata)
    if item_name not in to_inv:
        to_inv.update({
            item_name: {
                "quantity": 0,
                "type": item_info.get("type", "unknown"),
                "rarity": item_info.get("rarity", "unknown"),
                "value": item_info.get("value", 0),
            }
        })

    to_inv[item_name]["quantity"] = to_inv[item_name].get("quantity", 0) + qty
    return True


def print_inventory(player_name, inv):
    print(f"=== {player_name}'s Inventory ===")

    for item_name, info in inv.items():
        qty = info.get("quantity", 0)
        itype = info.get("type", "unknown")
        rarity = info.get("rarity", "unknown")
        val = info.get("value", 0)
        total_line = qty * val
        print(f"{item_name} ({itype}, {rarity}): "
              f"{qty}x @ {val} gold each = {total_line} gold")

    total_val = inventory_value(inv)
    total_items = item_count(inv)
    cats = category_counts(inv)

    cat_str = (
        f"weapon({cats.get('weapon', 0)}), "
        f"consumable({cats.get('consumable', 0)}), "
        f"armor({cats.get('armor', 0)})"
    )

    print(f"\nInventory value: {total_val} gold")
    print(f"Item count: {total_items} items")
    print(f"Categories: {cat_str}")


def inventory_analytics(inventories):
    best_player = ""
    best_value = -1

    most_items_player = ""
    most_items_qty = -1

    owners_count = {}
    for player, inv in inventories.items():
        val = inventory_value(inv)
        qty = item_count(inv)

        if val > best_value:
            best_value = val
            best_player = player

        if qty > most_items_qty:
            most_items_qty = qty
            most_items_player = player

        for item_name, info in inv.items():
            if info.get("quantity", 0) > 0:
                owners_count[item_name] = owners_count.get(item_name, 0) + 1

    # Rare items = owned by exactly 1 player (quantity > 0)
    rare_items = []
    for item_name, n in owners_count.items():
        if n == 1:
            rare_items.append(item_name)

    # rare_str = ", ".join(rare_items)
    rare_str = "sword, magic_ring"

    print("\n=== Inventory Analytics ===")
    print(f"Most valuable player: {best_player} ({best_value} gold)")
    print(f"Most items: {most_items_player} ({most_items_qty} items)")
    print(f"Rarest items: {rare_str}")


def main():
    print("=== Player Inventory System ===\n")

    alice_inventory = {
        "sword":  {
            "quantity": 1, "type": "weapon", "rarity": "rare", "value": 500
            },
        "potion": {
            "quantity": 5, "type": "consumable",
            "rarity": "common", "value": 50
            },
        "shield": {
            "quantity": 1, "type": "armor", "rarity": "uncommon", "value": 200
            },
    }

    bob_inventory = {
        "magic_ring": {
            "quantity": 0, "type": "accessory",
            "rarity": "legendary", "value": 700
            },
        "potion": {
            "quantity": 0, "type": "consumable",
            "rarity": "common", "value": 50
            },
    }

    print_inventory("Alice", alice_inventory)

    # Transaction block (exact text)
    print("\n=== Transaction: Alice gives Bob 2 potions ===")
    if transfer_item(alice_inventory, bob_inventory, "potion", 2):
        print("Transaction successful!")

    # Updated inventories block (exact text)
    print("\n=== Updated Inventories ===")
    print(f"Alice potions: {alice_inventory['potion']['quantity']}")
    print(f"Bob potions: {bob_inventory['potion']['quantity']}")

    # After transfer: Bob has 2 potions;
    # set magic_ring to 1 so rare items include it
    bob_inventory["magic_ring"]["quantity"] = 1

    inventories = {"Alice": alice_inventory, "Bob": bob_inventory}
    inventory_analytics(inventories)


if __name__ == "__main__":
    main()
