import json
from flask import Flask, request, render_template, jsonify
import os

app = Flask(__name__)

# Path to recipes.json
RECIPES_FILE = 'recipes.json'

def load_recipes():
    """Load recipes from JSON file"""
    try:
        if os.path.exists(RECIPES_FILE):
            with open(RECIPES_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # If file doesn't exist, create it with initial data
            initial_recipes = [
                {
                    "id": 1,
                    "title": "Spaghetti Carbonara",
                    "ingredients": ["200g spaghetti", "2 eggs", "100g pancetta", "50g parmesan cheese", "Black pepper"],
                    "instructions": "1. Cook spaghetti according to package directions\n2. Fry pancetta until crispy\n3. Beat eggs with grated parmesan\n4. Mix everything together off the heat\n5. Season with black pepper",
                    "meal_type": "dinner",
                    "prep_time": 25,
                    "servings": 2,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 2,
                    "title": "Blueberry Pancakes",
                    "ingredients": ["1 cup all-purpose flour", "1 tablespoon sugar", "1 teaspoon baking powder", "1 egg", "3/4 cup milk", "1/2 cup blueberries", "Butter for cooking"],
                    "instructions": "1. Mix dry ingredients in a bowl\n2. Add egg and milk, mix until just combined\n3. Gently fold in blueberries\n4. Heat a pan with butter\n5. Pour batter and cook until bubbles form\n6. Flip and cook until golden brown",
                    "meal_type": "breakfast",
                    "prep_time": 15,
                    "servings": 4,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 3,
                    "title": "Chicken Salad",
                    "ingredients": ["2 chicken breasts", "1 cup lettuce", "1 tomato", "1 cucumber", "2 tablespoons olive oil", "1 lemon", "Salt and pepper"],
                    "instructions": "1. Grill chicken until cooked through\n2. Chop vegetables\n3. Slice chicken\n4. Mix everything in a bowl\n5. Add olive oil and lemon juice\n6. Season with salt and pepper",
                    "meal_type": "lunch",
                    "prep_time": 20,
                    "servings": 2,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 4,
                    "title": "Chocolate Cake",
                    "ingredients": ["1 3/4 cups flour", "2 cups sugar", "3/4 cup cocoa powder", "2 teaspoons baking soda", "1 teaspoon baking powder", "2 eggs", "1 cup milk", "1/2 cup oil"],
                    "instructions": "1. Preheat oven to 350°F (175°C)\n2. Mix dry ingredients\n3. Add wet ingredients\n4. Pour into greased pan\n5. Bake for 30-35 minutes\n6. Let cool before serving",
                    "meal_type": "dessert",
                    "prep_time": 45,
                    "servings": 8,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 5,
                    "title": "Vegetable Stir Fry",
                    "ingredients": ["1 bell pepper", "1 carrot", "1 onion", "2 cloves garlic", "1 cup broccoli", "2 tablespoons soy sauce", "1 tablespoon oil"],
                    "instructions": "1. Chop all vegetables\n2. Heat oil in a pan\n3. Add garlic and onion, sauté\n4. Add remaining vegetables\n5. Cook for 5-7 minutes\n6. Add soy sauce and serve",
                    "meal_type": "dinner",
                    "prep_time": 15,
                    "servings": 2,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 6,
                    "title": "Fruit Smoothie",
                    "ingredients": ["1 banana", "1 cup strawberries", "1/2 cup yogurt", "1/2 cup orange juice", "1 tablespoon honey"],
                    "instructions": "1. Peel and chop banana\n2. Wash strawberries\n3. Add all ingredients to blender\n4. Blend until smooth\n5. Pour into glasses and serve",
                    "meal_type": "snack",
                    "prep_time": 5,
                    "servings": 2,
                    "created_at": "2024-01-20"
                },
                {
                    "id": 7,
                    "title": "Grilled Cheese Sandwich",
                    "ingredients": ["2 slices bread", "2 slices cheese", "1 tablespoon butter"],
                    "instructions": "1. Butter one side of each bread slice\n2. Place cheese between bread slices\n3. Heat pan over medium heat\n4. Cook sandwich until golden brown\n5. Flip and cook other side",
                    "meal_type": "lunch",
                    "prep_time": 10,
                    "servings": 1,
                    "created_at": "2024-01-20"
                }
            ]
            with open(RECIPES_FILE, 'w', encoding='utf-8') as f:
                json.dump(initial_recipes, f, indent=4)
            return initial_recipes
    except Exception as e:
        print(f"Error loading recipes: {e}")
        return []

def save_recipes(recipes_data):
    """Save recipes to JSON file"""
    try:
        with open(RECIPES_FILE, 'w', encoding='utf-8') as f:
            json.dump(recipes_data, f, indent=4)
        return True
    except Exception as e:
        print(f"Error saving recipes: {e}")
        return False

# ---------------- Root Route ----------------
@app.route("/")
def index():
    """Serve the main HTML page"""
    return render_template('index.html')

# ---------------- Recipes API Routes ----------------
@app.route("/api/recipes", methods=['GET'])
def get_recipes():
    """Get all recipes"""
    recipes = load_recipes()
    return jsonify(recipes)

@app.route("/api/recipes/<int:recipe_id>", methods=['GET'])
def get_recipe_by_id(recipe_id):
    """Get a specific recipe by ID"""
    recipes = load_recipes()
    for recipe in recipes:
        if recipe['id'] == recipe_id:
            return jsonify(recipe)
    return jsonify({"error": "Recipe not found"}), 404

@app.route("/api/recipes", methods=['POST'])
def create_recipe():
    """Create a new recipe"""
    recipes = load_recipes()
    new_recipe = request.get_json()
    
    # Generate new ID
    max_id = max([recipe['id'] for recipe in recipes]) if recipes else 0
    new_recipe['id'] = max_id + 1
    
    # Add created_at date
    if 'created_at' not in new_recipe:
        new_recipe['created_at'] = "2024-01-20"
    
    recipes.append(new_recipe)
    save_recipes(recipes)
    return jsonify({"message": "Recipe created", "id": new_recipe['id']}), 201

@app.route("/api/recipes/<int:recipe_id>", methods=['PUT'])
def update_recipe(recipe_id):
    """Update an existing recipe"""
    recipes = load_recipes()
    updated_data = request.get_json()
    
    for i, recipe in enumerate(recipes):
        if recipe['id'] == recipe_id:
            # Preserve the ID and created_at date
            updated_data['id'] = recipe_id
            updated_data['created_at'] = recipe.get('created_at', "2024-01-20")
            
            # Update the recipe
            recipes[i] = updated_data
            save_recipes(recipes)
            return jsonify({"message": "Recipe updated"}), 200
    
    return jsonify({"error": "Recipe not found"}), 404

@app.route("/api/recipes/<int:recipe_id>", methods=['DELETE'])
def delete_recipe(recipe_id):
    """Delete a recipe"""
    recipes = load_recipes()
    
    for i, recipe in enumerate(recipes):
        if recipe['id'] == recipe_id:
            deleted_recipe = recipes.pop(i)
            save_recipes(recipes)
            return jsonify({"message": "Recipe deleted"}), 200
    
    return jsonify({"error": "Recipe not found"}), 404

@app.route("/api/recipes/search", methods=['POST'])
def search_recipes():
    """Search recipes - FIXED VERSION"""
    recipes = load_recipes()
    data = request.get_json()
    
    if not data:
        return jsonify(recipes)
    
    search_text = data.get('search_text', '').lower()
    field = data.get('field', 'all')
    
    # If no search text, return all recipes
    if not search_text:
        return jsonify(recipes)
    
    results = []
    
    for recipe in recipes:
        found = False
        
        # Search in title
        if field == 'all' or field == 'title':
            if search_text in recipe['title'].lower():
                found = True
        
        # Search in ingredients
        if not found and (field == 'all' or field == 'ingredients'):
            for ingredient in recipe['ingredients']:
                if search_text in ingredient.lower():
                    found = True
                    break
        
        # Search in meal type
        if not found and (field == 'all' or field == 'meal_type'):
            if search_text in recipe['meal_type'].lower():
                found = True
        
        if found:
            results.append(recipe)
    
    return jsonify(results)

@app.route("/api/recipes/count", methods=['GET'])
def get_recipe_count():
    """Get total recipe count"""
    recipes = load_recipes()
    return jsonify({"count": len(recipes)})

if __name__ == "__main__":
    print("Recipe Manager API Starting...")
    print("=" * 50)
    print(f"Data file: {RECIPES_FILE}")
    print(f"Server running at: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)