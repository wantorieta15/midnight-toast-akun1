#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest - Akun 1 (@walta-exchange).

Writes one toast recipe to entry.txt: one slice of sourdough plus
four pantry ingredients (butter, honey, cinnamon, flaky sea salt).
The twist: the butter is browned first, so the toast tastes warm,
nutty and caramel-sweet at midnight.

Structure: the recipe is data, not one big string literal. A
``ToastRecipe`` object holds the title, the ingredient lines and the
method sentences; a ``RecipeWriter`` turns that data into the exact
entry text, validates it, and writes it out.
"""

import os

TITLE = "Midnight Brown-Butter Honey Toast"

INGREDIENTS = [
    ("1 thick slice", "sourdough bread"),
    ("1 tbsp", "butter"),
    ("1 tsp", "honey"),
    ("1 pinch", "ground cinnamon"),
    ("1 pinch", "flaky sea salt"),
]

METHOD_STEPS = [
    "Melt the butter in a small pan over medium heat, swirling, "
    "until it foams and turns amber and smells nutty, about 2 minutes.",
    "Meanwhile toast the sourdough until deeply golden and crisp "
    "at the edges.",
    "Brush the hot toast generously with the brown butter, letting "
    "it soak into every crumb.",
    "Drizzle with honey, dust with cinnamon, and finish with "
    "flaky sea salt.",
    "Eat right away, while the butter is still warm and the crust "
    "crackles.",
]

DEFAULT_OUT_DIR = "/output"
ENTRY_NAME = "entry.txt"
MAX_ENTRY_BYTES = 600


class ToastRecipe:
    """The recipe as structured data: title, ingredients, method."""

    def __init__(self, title, ingredients, method_steps):
        self.title = title
        self.ingredients = list(ingredients)
        self.method_steps = list(method_steps)

    def ingredient_lines(self):
        return [" ".join((amount, item)) for amount, item in self.ingredients]

    def method_paragraph(self):
        return " ".join(step.strip() for step in self.method_steps)

    def sections(self):
        return [
            self.title,
            "\n".join(self.ingredient_lines()),
            self.method_paragraph(),
        ]

    def render(self):
        return "\n\n".join(self.sections()) + "\n"


class RecipeWriter:
    """Validates rendered recipe text and writes it to entry.txt."""

    def __init__(self, out_dir):
        self.out_dir = out_dir

    @property
    def out_path(self):
        return os.path.join(self.out_dir, ENTRY_NAME)

    def validate(self, text):
        if not text.strip():
            raise ValueError("entry must not be only whitespace")
        size = len(text.encode("utf-8"))
        if not 1 <= size <= MAX_ENTRY_BYTES:
            raise ValueError(f"entry length {size} out of range")

    def write(self, text):
        self.validate(text)
        os.makedirs(self.out_dir, exist_ok=True)
        with open(self.out_path, "w", encoding="utf-8") as f:
            f.write(text)
        os.chmod(self.out_path, 0o644)
        return self.out_path


def resolve_out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUT_DIR


def build_recipe():
    return ToastRecipe(TITLE, INGREDIENTS, METHOD_STEPS)


def main() -> None:
    recipe = build_recipe()
    writer = RecipeWriter(resolve_out_dir())
    writer.write(recipe.render())


if __name__ == "__main__":
    main()
