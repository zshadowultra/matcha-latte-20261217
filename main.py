"""Entry for make.fun bounty u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0."""
import os

ENTRY = 'Iced matcha latte (about 300g): sift 3g ceremonial matcha into a bowl, add 50g water at 75C, whisk in a W motion 20 seconds until glossy with fine foam. Fill a glass with ice, pour in 180g cold milk and 10g sugar syrup, then slowly pour the matcha over the back of a spoon so it layers. Stir once before drinking. Tip: water above 80C turns matcha bitter; 75C keeps it sweet and green.'


def main():
    assert 1 <= len(ENTRY) <= 500, len(ENTRY)
    assert ENTRY.strip()
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
