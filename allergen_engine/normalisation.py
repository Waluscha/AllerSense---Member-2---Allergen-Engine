
import re

def clean_ingredient(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove unnecessary punctuation
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = " ".join(text.split())

    return text


# Test the function
samples = [
    " SOYA FLOUR! ",
    "Whey Protein",
    "  MILK   POWDER ",
    "GROUNDNUT FLOUR!!"
]

for sample in samples:
    print(sample, "->", clean_ingredient(sample))


import json
from pathlib import Path

database_path = (
    Path(__file__).parent / "ingredient_database.json"
)

with open(database_path, "r", encoding="utf-8") as file:
    database = json.load(file)


def find_standard_ingredient(text):

    cleaned_text = clean_ingredient(text)

    for ingredient in database["ingredients"]:

        standard_name = ingredient["name"]

        # Check standard ingredient name
        if cleaned_text == standard_name:
            return standard_name

        # Check ingredient aliases
        for alias in ingredient["aliases"]:

            cleaned_alias = clean_ingredient(alias)

            if cleaned_text == cleaned_alias:
                return standard_name

    return None


# Testing
test_ingredients = [
    "SOYA FLOUR",
    "Whey Protein",
    "Dried Milk",
    "GROUNDNUT FLOUR"
]

for item in test_ingredients:

    result = find_standard_ingredient(item)

    print(item, "->", result)
