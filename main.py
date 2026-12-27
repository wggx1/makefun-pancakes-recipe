"""Write the entry line to /output/entry.txt."""
import os

LINE = 'Whisk 2 cups flour, 2 tsp baking powder, 1 tsp soda, salt, 1.5 cups buttermilk, 2 eggs, melted butter; rest 10 min, fry on medium till bubbles stay open, flip once, serve with browned butter.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
