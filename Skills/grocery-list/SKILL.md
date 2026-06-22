---
name: grocery-list
description: Helps with quick, healthy weeknight meal planning by generating an organized grocery list from America's Test Kitchen.
category: productivity
---

# Grocery List Generator

## Overview
This skill will search America's Test Kitchen (www.americastestkitchen.com) for quick meals to cook (less than 60 minute). It uses a parsing script to deterministically extract the ingredients listed in each recipe from the page, then assembles a master grocery list in a logical order to help make shopping easy. 

## Constraints & Rules
1. **Source**: Only include recipes from `www.americastestkitchen.com`; Use the `web_search` and `web_extract` tools to browse for recipes on this site. Recipe URLs MUST look like `https://www.americastestkitchen.com/recipes/#####...`. Browse for recipes under the "weeknight-recipes" occasion, "favorite-one-pot-recipes" collection, and the "sheet-pan-dinners-recipes" collection.
2. **Time Limit**: Only include recipes where the total preparation/cooking time is <= 60 minutes. 
   - *Exceptions*: Recipes that involve \"slow cooking,\" \"crockpot\" methods, or \"marinating/brining\" (passive processes) are exempt from this rule and should be included even if their listed time exceeds 60 minutes.
3. **No Inference**: You MUST use the python script `atk_scraper.py` to obtain ingredients ONLY from the ingredients listing/section of the recipe. The do not assume ingredients based on culinary tradition. If an item isn't explicitly in the listing returned from `atk_scraper.py`, it must not be on the grocery list.

## Step-by-Step Process
1. **Create Scratch Sheet**: Create a temporary text file for making note of the ingredients in each recipe. This will be your working document.
2. **Extraction**: Fetch content from `www.americastestkitchen.com` URLs using `web_extract`.Browse for recipes under the "weeknight-recipes" occasion, "favorite-one-pot-recipes" collection, and the "sheet-pan-dinners-recipes" collection.
3. **Filtering**: Evaluate each recipe against the Time Rule. 
   - If, when reviewing the recipe, it says the cook time is > 60 minutes, stop processing IMMEDIATELY and select another recipe.
   - If its listed time <= 60 minutes, keep it for processing by saving it in your scratch sheet. 
4. Ingredient Extraction: For each recipe selected and present on the scratch sheet, call `atk_scraper.py` by passing the URL for each recipe as a parameter. The output of this program will provide the ingredients for the recipe as an array. Save these values to your scratch sheet. You MUST include quantities (e.g., '1 cup', '32 oz') and specific descriptors (e.g., 'frozen', 'ripe'). Write these exactly as stated into your scratch sheet. Do this for each recipe in your queue, appending ingredients to the bottom of your scratch sheet.
5. Aggregation: Iterate through your scratch sheet and combine duplicate items across different recipes into a single entry. You MUST calculate and include an estimated quantity that satisfies all uses of the ingredient across all recipes (e.g., '2 lbs chicken' or '40 oz chicken broth'). If specific descriptors were in the source (e.g., \"frozen\"), they must be retained in the final item name.
   - *Good Example:* \"2 bulbs of garlic (6-8 cloves for Penne Vodka and another 10-12 cloves for Roasted Chicken)\".
   - *Good Example:* \"40 oz chicken broth (32 oz, typically one carton for Scallop Risotto and another 8 oz for Glazed Chicken)\".
   - *Good Example:* \"1/4 tsp of crushed red pepper \".
   - *Bad Example:* \"Ground Beef\".
   - *Bad Example:* \"onions\".
   - *Bad Example:* \"chicken broth\".
6. **Formatting & Organization**: Organize the final list into the following exact order:
   1. Produce/Fruits/Vegetables/Fruit juices
   2. Deli
   3. Meat/Seafood/Poultry
   4. Baking/Spices/Honey
   5. Dry Items & Canned Goods
   6. Oils and Vinegars
   7. Condiments
   8. Frozen Foods
   9. Milk/Dairy/Cream
   10. Bread
   11. Miscellaneous (does not fit any of the above categories and is not Alcohol)
   12. Alcohol (at the very bottom)
7. **Cross Check**: BPerform a final cross-check against your scratch list. Every item in your output  MUST have a direct corresponding reference in your scratch sheet from the source URLs. Remove any items that are "hallucinated" or added by inference (e.g., adding "Oil" just because it's common, unless the recipe explicitly lists it).

## Output Format
At the top of your list, include each recipe title and the URL. 
Provide a bulleted list for each category. If a section has no items, omit it from the final output. 
Include specific notes on condition if mentioned in the recipe (e.g., \"ripe,\" \"fresh,\" or \"large\").

## Example Calculation for Quantities
If Recipe A needs 1 lb of chicken and Recipe B needs 0.5 lbs:
Output: \"- approx. 1.5 lbs chicken\"

## Error Handling
If you hit any error from `atk_scraper.py`, stop and tell the user the error. Do not invent a workaround.

## Hard Forbid List
These are disqualifying — if you're about to do any of them, stop and re-read this file.

- Do not exec node, python, curl, or any other shell command to drive Chrome or talk to the Chrome DevTools Protocol. Hermes has a native browser plugin (Hermes browser …). Use it. If it errors, report the error to the user — do not hand-roll a workaround.
- Do not write temporary JS files to /tmp/ for browser automation. The only script allowed in this flow are the one in ~/.hermes/skills/productivity/grocery-list/scripts. No others.
- If the agent's reasoning ever says "let me try this a different way using CDP / exec / a JS file", stop. The rule is: one primitive, or a clear error back to the user. No fallbacks.