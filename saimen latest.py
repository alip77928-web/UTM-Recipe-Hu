import sys


# --- 1. Data and Utility Functions ---

def load_recipe_database():
    recipes = {
        # --- RICE DISHES ---
        "Nasi Lemak": {"rice", "coconut milk", "pandan leaf", "anchovies", "peanuts", "egg", "cucumber", "chili",
                       "onion", "shrimp paste"},
        "Nasi Goreng Kampung": {"rice", "anchovies", "spinach", "egg", "chili", "garlic", "onion", "shrimp paste",
                                "oil"},
        "Hainanese Chicken Rice": {"rice", "chicken", "ginger", "garlic", "pandan leaf", "soy sauce", "sesame oil",
                                   "cucumber"},
        "Claypot Chicken Rice": {"rice", "chicken", "dark soy sauce", "ginger", "dried mushroom", "salted fish", "oil"},
        "Nasi Kerabu": {"rice", "butterfly pea flower", "salted egg", "salted fish", "coconut flakes", "bean sprouts",
                        "cucumber", "chili sauce"},
        "Nasi Dagang": {"rice", "glutinous rice", "coconut milk", "ginger", "fenugreek seeds", "tuna curry",
                        "pickled vegetables"},
        "Nasi Kandar": {"rice", "chicken curry", "beef curry", "lady's finger", "salted egg", "papadom"},
        "Bubur Ayam": {"rice", "chicken", "ginger", "spring onion", "fried shallots", "sesame oil", "soy sauce"},
        "Nasi Goreng Cina": {"rice", "egg", "mixed vegetables", "garlic", "soy sauce", "oil", "white pepper"},
        "Nasi Goreng Pattaya": {"rice", "egg", "chicken", "mixed vegetables", "garlic", "ketchup", "oil"},

        # --- NOODLE DISHES ---
        "Uncle Roger's Egg Fried Rice": {"rice", "egg", "onion", "garlic", "soy sauce", "msg", "oil"},
        "Mee Goreng Mamak": {"yellow noodles", "egg", "tofu", "potato", "chili sauce", "soy sauce", "oil", "shrimp",
                             "lime"},
        "Char Kway Teow": {"flat rice noodles", "shrimp", "cockles", "egg", "bean sprouts", "chives", "soy sauce",
                           "lard/oil"},
        "Curry Laksa": {"egg noodles", "coconut milk", "shrimp", "chicken", "tofu", "bean sprouts", "curry paste",
                        "chili"},
        "Asam Laksa": {"rice noodles", "mackerel", "tamarind", "pineapple", "cucumber", "onion", "mint", "chili",
                       "shrimp paste"},
        "Maggi Goreng": {"instant noodles", "egg", "onion", "garlic", "chili sauce", "soy sauce", "vegetables", "oil"},
        "Hokkien Mee (KL)": {"yellow noodles", "dark soy sauce", "pork/chicken", "shrimp", "cabbage", "lard", "garlic"},
        "Pan Mee": {"flour", "egg", "anchovies", "minced meat", "mushroom", "spinach", "garlic", "soy sauce"},
        "Mee Rebus": {"yellow noodles", "sweet potato", "shrimp", "tofu", "egg", "bean sprouts", "lime", "chili"},
        "Laksam": {"rice noodle rolls", "fish", "coconut milk", "black pepper", "onion", "ginger", "chili",
                   "long beans"},

        # --- MEAT & SEAFOOD DISHES ---
        "Ayam Masak Merah": {"chicken", "tomato paste", "onion", "garlic", "ginger", "sugar", "oil", "salt", "chili"},
        "Beef Rendang": {"beef", "coconut milk", "toasted coconut", "lemongrass", "turmeric leaf", "galangal", "onion",
                         "chili"},
        "Kari Ayam (Chicken Curry)": {"chicken", "potato", "coconut milk", "curry powder", "onion", "garlic", "ginger",
                                      "curry leaf"},
        "Ayam Goreng Berempah": {"chicken", "lemongrass", "ginger", "garlic", "turmeric", "coriander powder",
                                 "curry leaf", "oil"},
        "Ikan Bakar (Grilled Fish)": {"fish", "chili paste", "tamarind", "onion", "garlic", "banana leaf", "oil"},
        "Ayam Goreng Kunyit": {"chicken", "turmeric powder", "long beans", "onion", "garlic", "chili", "salt"},
        "Sambal Sotong": {"squid", "chili paste", "onion", "garlic", "tamarind", "sugar", "salt"},
        "Butter Chicken (Malaysian)": {"chicken", "butter", "curry leaf", "bird's eye chili", "evaporated milk",
                                       "garlic", "sugar"},
        "Marmite Chicken": {"chicken", "marmite", "honey", "soy sauce", "maltose", "garlic", "oil"},
        "Daging Masak Kicap": {"beef", "soy sauce", "onion", "garlic", "ginger", "chili", "cinnamon", "star anise"},
        "Asam Pedas Fish": {"fish", "tamarind", "okra", "tomato", "chili paste", "onion", "ginger", "garlic",
                            "laksa leaf"},
        "Ayam Masak Lemak": {"chicken", "coconut milk", "turmeric", "lemongrass", "bird's eye chili", "onion"},
        "Satay Ayam": {"chicken", "lemongrass", "turmeric", "onion", "garlic", "sugar", "peanut sauce", "cucumber"},
        "Prawn Sambal": {"prawns", "chili paste", "onion", "garlic", "tamarind", "sugar", "petai (stink beans)"},

        # --- VEGETABLES & SIDES ---
        "Kangkung Belacan": {"water spinach", "shrimp paste", "chili", "garlic", "onion", "oil"},
        "Telur Sambal": {"egg", "chili paste", "onion", "garlic", "tomato", "sugar", "oil"},
        "Sayur Campur": {"cabbage", "carrot", "broccoli", "garlic", "oyster sauce", "oil"},
        "Roti Canai": {"flour", "water", "salt", "ghee/butter", "sugar"},
        "Murtabak": {"flour", "minced meat", "onion", "egg", "garlic", "curry powder"},
        "Begedil (Potato Patties)": {"potato", "minced meat", "celery", "fried shallots", "egg", "white pepper",
                                     "salt"},
        "Omelette (Telur Dadar)": {"egg", "onion", "chili", "salt", "oil"},
        "Dalca (Lentil Stew)": {"lentils", "carrot", "potato", "eggplant", "curry powder", "coconut milk", "onion"},

        # --- SNACKS & DESSERTS ---
        "Apam Balik": {"flour", "peanuts", "corn", "sugar", "butter", "egg", "baking powder"},
        "Karipap (Curry Puff)": {"flour", "potato", "chicken", "curry powder", "onion", "butter", "oil"},
        "Pisang Goreng": {"banana", "flour", "rice flour", "turmeric", "salt", "oil"},
        "Cendol": {"shaved ice", "green jelly", "coconut milk", "palm sugar", "red beans"},
        "Ais Kacang (ABC)": {"shaved ice", "palm sugar", "condensed milk", "sweet corn", "red beans", "grass jelly",
                             "peanuts"},
        "Kuih Dadar": {"flour", "shredded coconut", "palm sugar", "pandan leaf", "egg", "salt"},
        "Kaya Toast": {"bread", "butter", "coconut jam (kaya)", "egg"},
        "Ondeh-Ondeh": {"glutinous rice flour", "palm sugar", "shredded coconut", "pandan leaf", "salt"}
    }
    return recipes


# --- 2. Input Handling and Exception Handling ---

def safe_menu_choice(prompt):
    while True:
        try:
            choice = input(prompt)
            return int(choice)
        except ValueError:
            print("❌ Invalid input. Please enter a menu number only.")


# --- 3. Inventory Management Functions ---

def display_inventory(user_inventory):
    print("\n--- 🛒 Current Ingredient Inventory ---")
    if not user_inventory:
        print("Inventory is empty.")
    else:
        for i, item in enumerate(sorted(user_inventory)):
            print(f"  {i + 1}. {item.title()}")
    print("---------------------------------------")


def add_ingredients(user_inventory, raw_input):
    # Split by comma, strip whitespace, and convert to lowercase
    items = [item.strip().lower() for item in raw_input.split(',')]

    added_count = 0
    for item in items:
        if item:  # Skip empty strings
            if item not in user_inventory:
                user_inventory.add(item)
                print(f"✅ '{item.title()}' added to inventory.")
                added_count += 1
            else:
                print(f"⚠️ '{item.title()}' is already in inventory.")

    if added_count > 0:
        print(f"Summary: {added_count} new item(s) processed.")
    return user_inventory


def remove_ingredients(user_inventory, raw_input):
    items = [item.strip().lower() for item in raw_input.split(',')]
    for item in items:
        try:
            user_inventory.remove(item)
            print(f"🗑️ '{item.title()}' removed from inventory.")
        except KeyError:
            print(f"❌ '{item.title()}' was not found in your inventory.")
    return user_inventory


# --- 4. Core Recommendation Logic ---

def recommend_recipes(recipes_data, user_inventory):
    recommended_list = []

    for recipe_name, required_ingredients in recipes_data.items():
        # Calculate missing ingredients using set subtraction
        missing_ingredients = required_ingredients - user_inventory

        if not missing_ingredients:
            recommended_list.append((recipe_name, "Ready to Cook!"))
        elif len(missing_ingredients) <= 5:  # Show recipes missing 5 or fewer items
            missing_str = ', '.join(sorted(missing_ingredients)).title()
            recommended_list.append((recipe_name, f"Missing: {missing_str}"))

    return recommended_list


# --- 5. Main Program Flow ---

def main_program_flow():
    RECIPES = load_recipe_database()
    USER_INVENTORY = set()

    while True:
        print("\n===== 📱 Malaysian Recipe Recommender =====")
        print("1. Manage Ingredient Inventory (Add/Remove)")
        print("2. View Recipe Recommendations")
        print("3. Display Current Inventory")
        print("4. Exit Program")
        print("===========================================")

        choice = safe_menu_choice("Please enter your choice (1-4): ")

        if choice == 1:
            while True:
                print("\n--- Inventory Management ---")
                print("1. Add Ingredient(s) (e.g. rice, egg, salt)")
                print("2. Remove Ingredient(s)")
                print("3. Back to Main Menu")
                sub_choice = safe_menu_choice("Choice: ")

                if sub_choice == 1:
                    new_input = input("Enter ingredients separated by commas: ")
                    add_ingredients(USER_INVENTORY, new_input)
                elif sub_choice == 2:
                    remove_input = input("Enter ingredients to remove (separated by commas): ")
                    remove_ingredients(USER_INVENTORY, remove_input)
                elif sub_choice == 3:
                    break
                else:
                    print("Invalid choice.")

        elif choice == 2:
            if not USER_INVENTORY:
                print("\n⚠️ Your inventory is empty. Please add ingredients first.")
                continue

            recommendations = recommend_recipes(RECIPES, USER_INVENTORY)

            print("\n===== 🍽️ Recommendation Results 🍽️ =====")
            if recommendations:
                for name, status in recommendations:
                    print(f"- **{name}**: {status}")
            else:
                print("No matching recipes found based on your current items.")
            print("==========================================")

        elif choice == 3:
            display_inventory(USER_INVENTORY)

        elif choice == 4:
            print("Thank you for using the Recipe Recommender. Goodbye!")
            sys.exit()

        else:
            print("Choice not recognized. Please try again.")


if __name__ == "__main__":
    main_program_flow()