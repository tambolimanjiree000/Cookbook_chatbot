from flask import Flask, render_template, request, jsonify
import pickle
import json
import random
import os
import re

app = Flask(__name__, template_folder=os.path.join(os.getcwd(), 'templates'))

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

with open('intents.json', encoding='utf-8') as file:
    data = json.load(file)

# 🍲 Recipes Database (20+)
recipes = {

"pasta": """🍝 Pasta Recipe

Ingredients:
- 1 cup pasta
- 1 cup tomato sauce
- 2 garlic cloves
- Salt

Steps:
1. Boil pasta in salted water
2. Heat sauce with garlic
3. Mix pasta with sauce
4. Serve hot

Time: 20 mins""",

"pizza": """🍕 Pizza Recipe

Ingredients:
- Pizza base
- Cheese
- Vegetables
- Tomato sauce

Steps:
1. Spread sauce on base
2. Add veggies and cheese
3. Bake at 180°C for 15 mins
4. Serve hot

Time: 20 mins""",

"burger": """🍔 Burger Recipe

Ingredients:
- Burger bun
- Veg/chicken patty
- Lettuce, tomato
- Sauce

Steps:
1. Cook patty
2. Toast buns
3. Assemble with veggies and sauce
4. Serve

Time: 15 mins""",

"biryani": """🍛 Biryani Recipe

Ingredients:
- 1 cup rice
- Vegetables or chicken
- Spices
- Onion

Steps:
1. Cook rice separately
2. Prepare masala
3. Layer rice and masala
4. Cook on low flame

Time: 40 mins""",

"poha": """🍛 Poha Recipe

Ingredients:
- 1 cup poha
- Onion, mustard seeds
- Curry leaves, turmeric
- Lemon juice

Steps:
1. Wash poha
2. Heat oil, add mustard seeds
3. Add onion and spices
4. Mix poha and cook
5. Add lemon juice

Time: 15 mins""",

"upma": """🍲 Upma Recipe

Ingredients:
- 1 cup rava
- Vegetables
- Mustard seeds
- Salt

Steps:
1. Roast rava
2. Cook vegetables
3. Add water and salt
4. Add rava and cook

Time: 15 mins""",

"idli": """🍘 Idli Recipe

Ingredients:
- Idli batter

Steps:
1. Pour batter in moulds
2. Steam for 15 mins
3. Serve with chutney

Time: 20 mins""",

"dosa": """🥞 Dosa Recipe

Ingredients:
- Dosa batter
- Oil

Steps:
1. Spread batter on pan
2. Cook till crispy
3. Serve hot

Time: 20 mins""",

"puran poli": """🥟 Puran Poli Recipe

Ingredients:
- Chana dal
- Jaggery
- Wheat flour
- Cardamom

Steps:
1. Cook dal and mash
2. Add jaggery and cook
3. Make dough
4. Stuff and roll
5. Cook with ghee

Time: 40 mins""",

"dal": """🍲 Dal Recipe

Ingredients:
- Lentils
- Onion, tomato
- Spices

Steps:
1. Cook dal
2. Prepare tadka
3. Mix and simmer

Time: 25 mins""",

"chapati": """🫓 Chapati Recipe

Ingredients:
- Wheat flour
- Water

Steps:
1. Make dough
2. Roll chapati
3. Cook on tawa

Time: 20 mins""",

"rajma": """🍛 Rajma Recipe

Ingredients:
- Kidney beans
- Onion, tomato
- Spices

Steps:
1. Soak rajma overnight
2. Cook in pressure cooker
3. Prepare masala
4. Mix and cook

Time: 35 mins""",

"chole": """🍛 Chole Recipe

Ingredients:
- Chickpeas
- Onion, tomato
- Spices

Steps:
1. Soak chole overnight
2. Cook chole
3. Prepare masala
4. Mix and cook

Time: 35 mins""",

"paneer": """🧀 Paneer Curry

Ingredients:
- Paneer cubes
- Onion, tomato
- Spices

Steps:
1. Cook onion and tomato
2. Add spices
3. Add paneer
4. Cook for 10 mins

Time: 25 mins""",

"palak paneer": """🥬 Palak Paneer

Ingredients:
- Spinach
- Paneer
- Garlic

Steps:
1. Boil spinach and grind
2. Cook with spices
3. Add paneer

Time: 30 mins""",

"veg pulao": """🍚 Veg Pulao

Ingredients:
- Rice
- Vegetables
- Spices

Steps:
1. Heat oil and add spices
2. Add vegetables
3. Add rice and water
4. Cook

Time: 25 mins""",

"khichdi": """🍛 Khichdi

Ingredients:
- Rice, dal
- Turmeric

Steps:
1. Wash rice and dal
2. Cook together
3. Serve hot

Time: 25 mins""",

"salad": """🥗 Salad

Ingredients:
- Cucumber, tomato
- Carrot
- Lemon juice

Steps:
1. Chop vegetables
2. Mix all
3. Add lemon

Time: 5 mins""",

"oats": """🥣 Oats

Ingredients:
- Oats
- Milk
- Fruits

Steps:
1. Cook oats
2. Add fruits
3. Serve

Time: 10 mins""",

"smoothie": """🥤 Smoothie

Ingredients:
- Banana
- Milk
- Honey

Steps:
1. Blend all ingredients
2. Serve chilled

Time: 5 mins""",

"soup": """🍲 Vegetable Soup

Ingredients:
- Vegetables
- Salt, pepper

Steps:
1. Boil vegetables
2. Blend
3. Add seasoning

Time: 20 mins""",

"sprouts": """🌱 Sprouts Salad

Ingredients:
- Sprouts
- Onion, tomato

Steps:
1. Mix everything
2. Add lemon juice

Time: 10 mins""",

"cake": """🎂 Cake

Ingredients:
- Flour
- Sugar
- Eggs

Steps:
1. Mix ingredients
2. Bake at 180°C
3. Cool and serve

Time: 40 mins""",

"pancake": """🥞 Pancake

Ingredients:
- Flour
- Milk
- Eggs

Steps:
1. Prepare batter
2. Cook on pan

Time: 15 mins""",

"gulab jamun": """🍡 Gulab Jamun

Ingredients:
- Milk powder
- Sugar syrup

Steps:
1. Make dough balls
2. Fry them
3. Dip in syrup

Time: 30 mins""",

"kheer": """🍮 Kheer

Ingredients:
- Milk
- Rice
- Sugar

Steps:
1. Boil milk
2. Add rice
3. Cook and sweeten

Time: 30 mins""",

"tea": """☕ Tea

Ingredients:
- Tea leaves
- Milk

Steps:
1. Boil water
2. Add tea leaves
3. Add milk

Time: 5 mins""",

"coffee": """☕ Coffee

Ingredients:
- Coffee powder
- Milk

Steps:
1. Boil milk
2. Add coffee

Time: 5 mins"""
}

# 📜 Recipe list
recipe_list = "🍲 Available Recipes:\n\n" + "\n".join([f"• {r.title()}" for r in recipes.keys()])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def chatbot_response():
    user_input = request.json["message"].lower()

    # 🔥 Clean words (handles punctuation)
    words = re.findall(r'\b\w+\b', user_input)

    # ✅ 1. Check specific recipe FIRST
    for recipe in recipes:
        if recipe in user_input:
            return jsonify({"response": recipes[recipe]})

    # ✅ 2. Show recipe list (flexible)
    if (
        ("recipe" in user_input and ("list" in user_input or "show" in user_input or "available" in user_input))
        or "what can i cook" in user_input
        or "recipes" in user_input
    ):
        return jsonify({"response": recipe_list})

    # ✅ 3. If cooking intent but recipe not found
    if "recipe" in user_input or "make" in user_input or "cook" in user_input:
        return jsonify({"response": "❌ Sorry, I don't have that recipe. Try something else 😊"})

    # ✅ 4. ML for greetings
    X = vectorizer.transform([user_input])
    tag = model.predict(X)[0]

    for intent in data["intents"]:
        if intent["tag"] == tag:
            return jsonify({"response": random.choice(intent["responses"])})

    # ✅ Final fallback
    return jsonify({"response": "❌ Sorry, I don't understand 😊"})


if __name__ == "__main__":
    app.run(debug=True)
