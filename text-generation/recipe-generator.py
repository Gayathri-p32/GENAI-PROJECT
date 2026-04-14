import requests
import json

# Step 1: Ask user for inputs
num_recipes = input("No of recipes (For example 5): ")
ingredients = input("List of ingredients (for example, chicken, potatoes ..): ")
filters = input("Any allergies or dietary restrictions (for example, gluten-free, nut-free, vegan ..). If none, type 'no': ")

# Step 2: Build prompt
prompt = (
    f"Show me {num_recipes} recipes for a dish with the following ingredients: {ingredients}. "
    f"Per recipe, list all the ingredients used. Avoid {filters}."
)

# Step 3: Call Ollama /api/generate for recipes
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama2:latest",
        "prompt": prompt,
        "stream": False
    }
)

recipe_output = response.json().get("response", "")
print("\n== Recipes ==\n")
print(recipe_output)

# Step 4: Build follow-up shopping list prompt
prompt2 = (
    "Now create a combined shopping list for the above recipes. "
    "Please group items together and remove duplicates. "
    "Do not include ingredients that I already mentioned I have."
)

new_prompt = f"{recipe_output}\n\n{prompt2}"

# Step 5: Call Ollama /api/generate for shopping list
shopping_response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama2:latest",
        "prompt": new_prompt,
        "stream": False
    }
)

shopping_output = shopping_response.json().get("response", "")

# Step 6: Print shopping list
print("\n== Shopping List ==\n")
print(shopping_output)
