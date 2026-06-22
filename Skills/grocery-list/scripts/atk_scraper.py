"""
atk_scraper.py — America's Test Kitchen Ingredient Scraper

For use by an AI agent as part of a skill invocation.

PURPOSE:
    Scrapes the ingredient list from a given America's Test Kitchen (ATK) recipe
    page and returns it as a Python list of strings, one ingredient per element.

USAGE:
    The agent must supply the full URL of the ATK recipe page as an argument to
    `fetch_ingredients(url)`. The URL should point to a recipe on
    americastestkitchen.com (e.g. https://www.americastestkitchen.com/recipes/...).

RETURNS:
    On success: a list of ingredient strings, e.g.
        ['2 cups chicken broth', '1 teaspoon salt', ...]
    On failure: an empty list. Failure reasons are printed to stdout and include:
        - HTTP/network errors
        - Expected DOM containers not found (the page structure may have changed)
        - No ingredient spans found within the resolved container
"""

import requests
from bs4 import BeautifulSoup


def fetch_ingredients(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # The recipe layout splits into a left column (ingredients) and a right
        # column (instructions). Scoping to the left column excludes instructions.
        left_container = soup.find(class_=lambda c: c and "RecipeV2Layout_left" in c)
        if not left_container:
            print("Error: Could not find the RecipeV2Layout_left container. The page structure may have changed.")
            return []

        # The left column renders three copies of the ingredient list for
        # responsive layout (mobile, desktop, and an unnamed default). Targeting
        # the desktop container ensures spans are collected exactly once.
        ingredients_container = left_container.find(class_=lambda c: c and "RecipeV2Layout_desktop" in c)
        if not ingredients_container:
            print("Error: Could not find the RecipeV2Layout_desktop container. The page structure may have changed.")
            return []

        # Each ingredient is rendered as a span with one of these two classes,
        # depending on the ATK component used to render it.
        target_spans = ingredients_container.find_all('span', class_=["mise-text", "Text-module_bodyPrimaryShort"])
        if not target_spans:
            print("Error: No ingredient spans found within the resolved container.")
            return []

        ingredients = [span.get_text(strip=True) for span in target_spans if span.get_text(strip=True)]
        return ingredients

    except requests.exceptions.RequestException as e:
        print(f"Error: HTTP or network failure — {e}")
        return []


if __name__ == "__main__":
    import sys
    url = sys.argv[1] if len(sys.argv) > 1 else ""
    if not url:
        print("Usage: python atk_scraper.py <recipe_url>")
        sys.exit(1)
    result = fetch_ingredients(url)
    print(result)
