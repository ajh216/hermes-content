---
name: grocery-list
description: Generates an organized grocery list from a set of recipe URLs while strictly adhering to time constraints and content filtering rules.
category: productivity
---

# Grocery List Generator

## Overview
This skill takes a list of recipe URLs and generates a consolidated, organized grocery list. It filters out recipes that are too complex and ignores non-essential \"noise\" from the source pages (like related links or suggested substitutions) to ensure only necessary items are listed.

## Constraints & Rules
1. **Time Limit**: Only include recipes where the total preparation/cooking time is <= 60 minutes.
   - *Exceptions*: Recipes that involve \"slow cooking,\" \"crockpot\" methods, or \"marinating/brining\" (passive processes) are exempt from this rule and should be included even if their listed time exceeds 60 minutes.
2. **Content Exclusion**: Do NOT include ingredients from the following sections:
   - \"Related Recipes\", \"More Like This\", \"Suggested for You\".
   - \"Comments\", \"Reviews\", or \"Questions\".
   - \"Substitutions\" or \"Alternative Ingredients\" (unless they are part of the main ingredient list).
3. **No Inference**: Do not assume ingredients based on culinary tradition. If an item isn't explicitly in the main recipe text, it must not be on the grocery list.
4. **Validation Pass**: Perform a final cross-check. Every item on the resulting list MUST have a direct corresponding mention in the source URLs. Remove any items that are \"hallucinated\" or added by inference (e.g., adding \"Oil\" just because it's common, unless the recipe explicitly lists it). 

## Step-by-Step Process
1. **Extraction**: Fetch content from all provided URLs using `web_extract`.
2. **Filtering**: Evaluate each recipe against the Time Rule. 
   - Identify if a recipe is \"slow-cook\" or \"crockpot\". 
   - If it is, or if its listed time <= 60 minutes, keep it for processing. Discard others.
3. **Ingredient Extraction**: Extract ingredients only from the main ingredient list of the valid recipes. Ignore all other sections.
4. **Aggregation**: Combine duplicate items across different recipes into a single entry with an estimated quantity based on total yields and servings. You MUST include an estimated quantity to satisfy all uses of the ingredient across all recipes.
   - *Good Example:* \"approx. 2 lbs chicken thighs\".
   - *Good Example:* \"2 bulbs of garlic (6-8 cloves for Penne Vodka and another 10-12 cloves for Roasted Chicken)\".
   - *Good Example:* \"40 oz chicken broth (32 oz, typically one carton for Scallop Risotto and another 8 oz for Glazed Chicken)\".
   - *Good Example:* \"1/4 tsp of crushed red pepper \".
   - *Bad Example:* \"Ground Beef\".
   - *Bad Example:* \"onions\".
   - *Bad Example:* \"chicken broth\".
5. **Formatting & Organization**: Organize the final list into the following exact order:
   1. Produce
   2. Deli
   3. Meat/Seafood/Poultry
   4. Baking/Spices
   5. Dry Items & Canned Goods
   6. Oils and Vinegars
   7. Condiments
   8. Frozen Foods
   9. Milk/Dairy
   10. Bread
   11. Miscellaneous (does not fit any of the above categories and is not Alcohol)
   12. Alcohol (at the very bottom)

## Output Format
**Ingredients**
Provide a bulleted list for each category. If a section has no items, omit it from the final output. 
Include specific notes on condition if mentioned in the recipe (e.g., \"ripe,\" \"fresh,\" or \"large\").
**Recipes**
Include the full URL to each recipe that you used to source ingredients from

## Example Calculation for Quantities
If Recipe A needs 1 lb of chicken and Recipe B needs 0.5 lbs:
Output: \"- approx. 1.5 lbs chicken\"
