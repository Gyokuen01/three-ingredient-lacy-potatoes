"""Three-ingredient lacy potatoes.

Prints a single 152-character recipe line: potatoes, butter, parmesan.
The method is smash, steam-dry, then roast hot until the edges lace
and crisp while the middles stay molten.
"""

EXPECTED_LENGTH = 152

RECIPE = (
    "Crush boiled baby potatoes flat, steam-dry 5 minutes, "
    "roast at 220°C in foaming butter till edges lace, "
    "shower parmesan: duck-fat crisp, molten middles."
)


def recipe() -> str:
    """Return the recipe line, validated to its exact intended length."""
    assert len(RECIPE) == EXPECTED_LENGTH, len(RECIPE)
    assert "\n" not in RECIPE
    return RECIPE


def main() -> None:
    print(recipe())


if __name__ == "__main__":
    main()
