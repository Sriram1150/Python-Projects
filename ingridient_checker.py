# Step 1: Define the list of required ingredients
required_ingredients = ["flour", "sugar", "eggs", "milk", "butter"]

# Step 2: Get the list of available ingredients from the user
available_ingredients = input("Enter the available ingredients (comma separated): ").split(",")
user_ingredients = [ingredient.strip().lower() for ingredient in available_ingredients]

# Step 3: Check if all required ingredients are available
missing_ingredients = [ingredient for ingredient in required_ingredients if ingredient not in user_ingredients]

if not missing_ingredients:
    print("All required ingredients are available.")
else:
    print(f"Missing ingredients: {', '.join(missing_ingredients)}")  