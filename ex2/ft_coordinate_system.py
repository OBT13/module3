import math

print("=== Game Coordinate System ===")


def distance(p1, p2):
    """Calculate Euclidean distance between two 3D points."""
    x1, y1, z1 = p1
    x2, y2, z2 = p2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def parse_coordinates(coord_str):
    """Parse a string like 'x,y,z' into a tuple (x, y, z)."""
    parts = coord_str.split(",")
    return (int(parts[0]), int(parts[1]), int(parts[2]))


# 1) Create a 3D position
position = (10, 20, 5)
origin = (0, 0, 0)

print(f"\nPosition created: {position}")
print(f"Distance between {origin} and {position}: "
      f"{distance(origin, position):.2f}")


# 2) Parsing valid coordinates
coord_str = "3,4,0"
print(f'\nParsing coordinates: "{coord_str}"')

try:
    parsed_position = parse_coordinates(coord_str)
    print(f"Parsed position: {parsed_position}")
    print(f"Distance between {origin} and {parsed_position}: "
          f"{distance(origin, parsed_position)}")

except ValueError as e:
    print(f"Error parsing coordinates: {e}")
    print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")


# 3) Parsing invalid coordinates
print('\nParsing invalid coordinates: "abc,def,ghi"')

try:
    parsed_position = parse_coordinates("abc,def,ghi")

except ValueError as e:
    print(f"Error parsing coordinates: {e}")
    print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")


# 4) Tuple unpacking demonstration
print("\nUnpacking demonstration:")
x, y, z = position
print(f"Player at x={x}, y={y}, z={z}")
print(f"Coordinates: X={x}, Y={y}, Z={z}")
