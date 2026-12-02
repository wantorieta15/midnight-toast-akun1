#!/usr/bin/env python3
"""The Midnight Toast Recipe Contest - Akun 1 (@walta-exchange).

Writes one toast recipe to /output/entry.txt:
one slice of sourdough + four pantry ingredients (butter, honey,
cinnamon, flaky sea salt). The twist: the butter is browned first,
so the toast tastes warm, nutty and caramel-sweet at midnight.
"""

import os

RECIPE = """Midnight Brown-Butter Honey Toast

1 thick slice sourdough bread
1 tbsp butter
1 tsp honey
1 pinch ground cinnamon
1 pinch flaky sea salt

Melt the butter in a small pan over medium heat, swirling, until it foams and turns amber and smells nutty, about 2 minutes. Meanwhile toast the sourdough until deeply golden and crisp at the edges. Brush the hot toast generously with the brown butter, letting it soak into every crumb. Drizzle with honey, dust with cinnamon, and finish with flaky sea salt. Eat right away, while the butter is still warm and the crust crackles."""

OUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
