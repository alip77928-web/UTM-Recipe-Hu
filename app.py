import streamlit as st


# --- 1. Full Recipe Database ---
def load_recipe_database():
    return {
        # --- RICE DISHES ---
        "Nasi Lemak": {"category": "Rice",
                       "ingredients": {"rice", "coconut milk", "pandan leaf", "anchovies", "peanuts", "egg", "cucumber",
                                       "chili", "onion", "shrimp paste"}, "budget": "Budget"},
        "Kampung Fried Rice": {"category": "Rice",
                               "ingredients": {"rice", "anchovies", "spinach", "egg", "chili", "garlic", "onion",
                                               "shrimp paste", "oil"}, "budget": "Budget"},
        "Hainanese Chicken Rice": {"category": "Rice",
                                   "ingredients": {"rice", "chicken", "ginger", "garlic", "pandan leaf", "soy sauce",
                                                   "sesame oil", "cucumber"}, "budget": "Medium"},
        "Claypot Chicken Rice": {"category": "Rice",
                                 "ingredients": {"rice", "chicken", "dark soy sauce", "ginger", "dried mushroom",
                                                 "salted fish", "oil"}, "budget": "Medium"},
        "Nasi Kerabu": {"category": "Rice",
                        "ingredients": {"rice", "butterfly pea flower", "salted egg", "salted fish", "coconut flakes",
                                        "bean sprouts", "cucumber", "chili sauce"}, "budget": "Medium"},
        "Nasi Dagang": {"category": "Rice",
                        "ingredients": {"rice", "glutinous rice", "coconut milk", "ginger", "fenugreek seeds",
                                        "tuna curry", "pickled vegetables"}, "budget": "Premium"},
        "Nasi Kandar": {"category": "Rice",
                        "ingredients": {"rice", "chicken curry", "beef curry", "lady's finger", "salted egg",
                                        "papadom"}, "budget": "Premium"},
        "Chicken Porridge (Bubur Ayam)": {"category": "Rice",
                                          "ingredients": {"rice", "chicken", "ginger", "spring onion", "fried shallots",
                                                          "sesame oil", "soy sauce"}, "budget": "Budget"},
        "Chinese Fried Rice": {"category": "Rice",
                               "ingredients": {"rice", "egg", "mixed vegetables", "garlic", "soy sauce", "oil",
                                               "white pepper"}, "budget": "Budget"},
        "Pattaya Fried Rice": {"category": "Rice",
                               "ingredients": {"rice", "egg", "chicken", "mixed vegetables", "garlic", "ketchup",
                                               "oil"}, "budget": "Budget"},
        "Uncle Roger's Egg Fried Rice": {"category": "Rice",
                                         "ingredients": {"rice", "egg", "onion", "garlic", "soy sauce", "msg", "oil"},
                                         "budget": "Budget"},

        # --- NOODLE DISHES ---
        "Mamak Fried Noodles": {"category": "Noodles",
                                "ingredients": {"yellow noodles", "egg", "tofu", "potato", "chili sauce", "soy sauce",
                                                "oil", "shrimp", "lime"}, "budget": "Budget"},
        "Char Kway Teow": {"category": "Noodles",
                           "ingredients": {"flat rice noodles", "shrimp", "cockles", "egg", "bean sprouts", "chives",
                                           "soy sauce", "oil"}, "budget": "Medium"},
        "Curry Laksa": {"category": "Noodles",
                        "ingredients": {"egg noodles", "coconut milk", "shrimp", "chicken", "tofu", "bean sprouts",
                                        "curry paste", "chili"}, "budget": "Medium"},
        "Asam Laksa": {"category": "Noodles",
                       "ingredients": {"rice noodles", "mackerel", "tamarind", "pineapple", "cucumber", "onion", "mint",
                                       "chili", "shrimp paste"}, "budget": "Medium"},
        "Maggi Goreng": {"category": "Noodles",
                         "ingredients": {"instant noodles", "egg", "onion", "garlic", "chili sauce", "soy sauce",
                                         "vegetables", "oil"}, "budget": "Budget"},
        "Hokkien Mee (KL)": {"category": "Noodles",
                             "ingredients": {"yellow noodles", "dark soy sauce", "chicken", "shrimp", "cabbage",
                                             "garlic"}, "budget": "Medium"},
        "Pan Mee": {"category": "Noodles",
                    "ingredients": {"flour", "egg", "anchovies", "minced meat", "mushroom", "spinach", "garlic",
                                    "soy sauce"}, "budget": "Budget"},
        "Mee Rebus": {"category": "Noodles",
                      "ingredients": {"yellow noodles", "sweet potato", "shrimp", "tofu", "egg", "bean sprouts", "lime",
                                      "chili"}, "budget": "Medium"},
        "Laksam": {"category": "Noodles",
                   "ingredients": {"rice noodle rolls", "fish", "coconut milk", "black pepper", "onion", "ginger",
                                   "chili", "long beans"}, "budget": "Medium"},

        # --- MEAT & SEAFOOD ---
        "Red Cooked Chicken (Masak Merah)": {"category": "Meat",
                                             "ingredients": {"chicken", "tomato paste", "onion", "garlic", "ginger",
                                                             "sugar", "oil", "salt", "chili"}, "budget": "Medium"},
        "Beef Rendang": {"category": "Meat",
                         "ingredients": {"beef", "coconut milk", "toasted coconut", "lemongrass", "turmeric leaf",
                                         "galangal", "onion", "chili"}, "budget": "Premium"},
        "Chicken Curry": {"category": "Meat",
                          "ingredients": {"chicken", "potato", "coconut milk", "curry powder", "onion", "garlic",
                                          "ginger", "curry leaf"}, "budget": "Medium"},
        "Spiced Fried Chicken": {"category": "Meat",
                                 "ingredients": {"chicken", "lemongrass", "ginger", "garlic", "turmeric",
                                                 "coriander powder", "curry leaf", "oil"}, "budget": "Medium"},
        "Grilled Fish (Ikan Bakar)": {"category": "Meat",
                                      "ingredients": {"fish", "chili paste", "tamarind", "onion", "garlic",
                                                      "banana leaf", "oil"}, "budget": "Medium"},
        "Turmeric Chicken": {"category": "Meat",
                             "ingredients": {"chicken", "turmeric powder", "long beans", "onion", "garlic", "chili",
                                             "salt"}, "budget": "Budget"},
        "Sambal Squid": {"category": "Meat",
                         "ingredients": {"squid", "chili paste", "onion", "garlic", "tamarind", "sugar", "salt"},
                         "budget": "Medium"},
        "Butter Chicken": {"category": "Meat",
                           "ingredients": {"chicken", "butter", "curry leaf", "bird's eye chili", "evaporated milk",
                                           "garlic", "sugar"}, "budget": "Medium"},
        "Marmite Chicken": {"category": "Meat",
                            "ingredients": {"chicken", "marmite", "honey", "soy sauce", "maltose", "garlic", "oil"},
                            "budget": "Medium"},
        "Beef in Soy Sauce (Masak Kicap)": {"category": "Meat",
                                            "ingredients": {"beef", "soy sauce", "onion", "garlic", "ginger", "chili",
                                                            "cinnamon", "star anise"}, "budget": "Medium"},
        "Asam Pedas Fish": {"category": "Meat",
                            "ingredients": {"fish", "tamarind", "okra", "tomato", "chili paste", "onion", "ginger",
                                            "garlic", "laksa leaf"}, "budget": "Medium"},
        "Turmeric Coconut Chicken (Masak Lemak)": {"category": "Meat",
                                                   "ingredients": {"chicken", "coconut milk", "turmeric", "lemongrass",
                                                                   "bird's eye chili", "onion"}, "budget": "Medium"},
        "Chicken Satay": {"category": "Meat",
                          "ingredients": {"chicken", "lemongrass", "turmeric", "onion", "garlic", "sugar",
                                          "peanut sauce", "cucumber"}, "budget": "Medium"},
        "Prawn Sambal": {"category": "Meat",
                         "ingredients": {"prawns", "chili paste", "onion", "garlic", "tamarind", "sugar", "petai"},
                         "budget": "Premium"},

        # --- VEGETABLES & SIDES ---
        "Kangkung Belacan": {"category": "Sides",
                             "ingredients": {"water spinach", "shrimp paste", "chili", "garlic", "onion", "oil"},
                             "budget": "Budget"},
        "Sambal Egg": {"category": "Sides",
                       "ingredients": {"egg", "chili paste", "onion", "garlic", "tomato", "sugar", "oil"},
                       "budget": "Budget"},
        "Mixed Vegetables": {"category": "Sides",
                             "ingredients": {"cabbage", "carrot", "broccoli", "garlic", "oyster sauce", "oil"},
                             "budget": "Budget"},
        "Roti Canai": {"category": "Sides", "ingredients": {"flour", "water", "salt", "ghee", "sugar"},
                       "budget": "Budget"},
        "Murtabak": {"category": "Sides",
                     "ingredients": {"flour", "minced meat", "onion", "egg", "garlic", "curry powder"},
                     "budget": "Medium"},
        "Potato Patties (Begedil)": {"category": "Sides",
                                     "ingredients": {"potato", "minced meat", "celery", "fried shallots", "egg",
                                                     "white pepper", "salt"}, "budget": "Budget"},
        "Omelette (Telur Dadar)": {"category": "Sides", "ingredients": {"egg", "onion", "chili", "salt", "oil"},
                                   "budget": "Budget"},
        "Lentil Stew (Dalca)": {"category": "Sides",
                                "ingredients": {"lentils", "carrot", "potato", "eggplant", "curry powder",
                                                "coconut milk", "onion"}, "budget": "Budget"},

        # --- SNACKS & DESSERTS ---
        "Apam Balik": {"category": "Dessert",
                       "ingredients": {"flour", "peanuts", "corn", "sugar", "butter", "egg", "baking powder"},
                       "budget": "Budget"},
        "Curry Puff": {"category": "Dessert",
                       "ingredients": {"flour", "potato", "chicken", "curry powder", "onion", "butter", "oil"},
                       "budget": "Budget"},
        "Banana Fritters (Pisang Goreng)": {"category": "Dessert",
                                            "ingredients": {"banana", "flour", "rice flour", "turmeric", "salt", "oil"},
                                            "budget": "Budget"},
        "Cendol": {"category": "Dessert",
                   "ingredients": {"shaved ice", "green jelly", "coconut milk", "palm sugar", "red beans"},
                   "budget": "Budget"},
        "Ais Kacang (ABC)": {"category": "Dessert",
                             "ingredients": {"shaved ice", "palm sugar", "condensed milk", "sweet corn", "red beans",
                                             "grass jelly", "peanuts"}, "budget": "Budget"},
        "Kuih Dadar": {"category": "Dessert",
                       "ingredients": {"flour", "shredded coconut", "palm sugar", "pandan leaf", "egg", "salt"},
                       "budget": "Budget"},
        "Kaya Toast": {"category": "Dessert", "ingredients": {"bread", "butter", "coconut jam", "egg"},
                       "budget": "Budget"},
        "Ondeh-Ondeh": {"category": "Dessert",
                        "ingredients": {"glutinous rice flour", "palm sugar", "shredded coconut", "pandan leaf",
                                        "salt"}, "budget": "Budget"}
    }


# --- 2. Enhanced UI Styling ---
st.set_page_config(page_title="UTM Recipe Hub", page_icon="🍛", layout="wide")

st.markdown("""
    <style>
    /* Global Styles */
    .stApp { background-color: #f8f9fa; }

    /* Header Container */
    .header-box {
        background: linear-gradient(135deg, #800000 0%, #a00000 100%);
        padding: 40px;
        border-radius: 20px;
        color: #FFD700 !important;
        text-align: center;
        border-bottom: 5px solid #FFD700;
        margin-bottom: 30px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }
    .header-box h1 { color: #FFD700 !important; font-weight: 800; }
    .header-box p { color: #ffffff !important; font-size: 1.2rem; }

    /* Recipe Cards */
    .recipe-card {
        background-color: #ffffff;
        padding: 25px;
        border-radius: 15px;
        border-left: 10px solid #800000;
        border-right: 1px solid #dee2e6;
        border-top: 1px solid #dee2e6;
        border-bottom: 1px solid #dee2e6;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        margin-bottom: 20px;
        transition: transform 0.2s;
    }
    .recipe-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0,0,0,0.1);
    }

    /* Text Colors inside cards */
    .recipe-title { color: #800000 !important; font-size: 1.5rem; font-weight: bold; margin-bottom: 5px; }
    .recipe-meta { color: #495057 !important; font-size: 0.95rem; margin-bottom: 10px; }
    .status-ready { color: #28a745 !important; font-weight: bold; font-size: 1.1rem; }
    .status-missing { color: #e67e22 !important; font-weight: bold; font-size: 1.1rem; }
    .missing-items { color: #dc3545 !important; font-style: italic; }

    /* Sidebar styling */
    section[data-testid="stSidebar"] { background-color: #ffffff; border-right: 1px solid #dee2e6; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. App Header ---
st.markdown("""
    <div class="header-box">
        <h1>🎓 UTM RECIPE HUB</h1>
        <p>Your Smart Cooking Companion in Campus</p>
    </div>
    """, unsafe_allow_html=True)

# --- 4. Sidebar Configuration ---
with st.sidebar:
    st.image("https://www.utm.my/wp-content/uploads/2021/11/logo-utm-horizontal.png", use_container_width=True)
    st.markdown("<h2 style='color: #800000;'>Filters</h2>", unsafe_allow_html=True)

    budget_filter = st.multiselect("Price Point:", ["Budget", "Medium", "Premium"],
                                   default=["Budget", "Medium", "Premium"])
    category_filter = st.multiselect("Meal Categories:", ["Rice", "Noodles", "Meat", "Sides", "Dessert"],
                                     default=["Rice", "Noodles", "Meat", "Sides", "Dessert"])

    st.divider()
    st.caption("© 2024 UTM Student Project")

# Load and Sync Data
recipes = load_recipe_database()
all_ingredients = sorted(list(set().union(*(r["ingredients"] for r in recipes.values()))))

# --- 5. Main Layout ---
col1, col2 = st.columns([1, 1.8])

with col1:
    st.markdown("<h3 style='color: #343a40;'>🛒 Your Pantry</h3>", unsafe_allow_html=True)
    st.write("Select the ingredients you currently have:")
    user_inventory = st.multiselect("Search ingredients:", options=all_ingredients, label_visibility="collapsed")

    if st.button("Find Recipes 🔍", use_container_width=True, type="primary"):
        st.session_state.search_triggered = True
    else:
        if 'search_triggered' not in st.session_state:
            st.session_state.search_triggered = False

# --- 6. Results Section ---
with col2:
    if st.session_state.search_triggered:
        inventory_set = set(user_inventory)
        results = []

        for name, info in recipes.items():
            if info["budget"] in budget_filter and info["category"] in category_filter:
                missing = info["ingredients"] - inventory_set
                results.append(
                    {"name": name, "missing": missing, "category": info["category"], "budget": info["budget"]})

        # Sort: Perfect matches first
        results = sorted(results, key=lambda x: len(x["missing"]))

        st.markdown("<h3 style='color: #343a40;'>🍽️ Cooking Suggestions</h3>", unsafe_allow_html=True)

        valid_results = [r for r in results if len(r["missing"]) <= 4]

        if not valid_results:
            st.warning("No recipes match your criteria. Try adding more ingredients!")
        else:
            for res in valid_results:
                num_missing = len(res["missing"])
                status_class = "status-ready" if num_missing == 0 else "status-missing"
                status_text = "✨ READY TO COOK" if num_missing == 0 else f"🟠 MISSING {num_missing} ITEMS"

                st.markdown(f"""
                    <div class="recipe-card">
                        <div class="recipe-title">{res['name']}</div>
                        <div class="recipe-meta"><b>Type:</b> {res['category']} | <b>Budget:</b> {res['budget']}</div>
                        <div class="{status_class}">{status_text}</div>
                    </div>
                """, unsafe_allow_html=True)

                if num_missing > 0:
                    missing_str = ", ".join(sorted(res['missing'])).title()
                    st.markdown(f"<p class='missing-items'><b>Needs:</b> {missing_str}</p>", unsafe_allow_html=True)
    else:
        st.info("Pick ingredients from the left panel and click 'Find Recipes' to begin!")