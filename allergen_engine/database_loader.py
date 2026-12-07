
import json
from pathlib import Path

# Locate the ingredient database
database_path = Path(__file__).parent / "ingredient_database.json"

# Open and read the JSON file
with open(database_path, "r", encoding="utf-8") as file:
    database = json.load(file)

# Display the allergens
print("\nALLERGENS IN ALLERSENSE")
print("-----------------------")

for allergen in database["allergens"]:
    print(allergen["name"])

# Display the ingredients
print("\nINGREDIENT KNOWLEDGE BASE")
print("-------------------------")

for ingredient in database["ingredients"]:
    print(
        ingredient["name"],
        "->",
        ingredient["allergen_id"]
    )

print("\nDatabase loaded successfully!")


def search_ingredient(search_name):

    search_name = search_name.lower().strip()

    for ingredient in database["ingredients"]:

        # Check the main ingredient name
        if search_name == ingredient["name"]:
            return ingredient

        # Check alternative names
        if search_name in ingredient["aliases"]:
            return ingredient

    return None


# Test the function
result = search_ingredient("whey protein")

if result:
    print("\nIngredient Found!")
    print("Name:", result["name"])
    print("Associated Allergen:", result["allergen_id"])
    print("Relationship:", result["relationship"])

else:
    print("\nIngredient not found.")
