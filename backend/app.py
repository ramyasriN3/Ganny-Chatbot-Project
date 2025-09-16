from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import numpy as np
import random
import os

# Create the Flask app instance
app = Flask(__name__)
# This is crucial for allowing your front-end to connect
CORS(app) 

# --- Ganny's Brain: Your Data and Model ---
# ⚠️ Step 1: Load your dataset
# Make sure your dataset file (e.g., 'meals.csv') is in the same folder as this file.
try:
    meal_data = pd.read_csv('datset.csv') # ⚠️ CHANGE THIS TO YOUR DATASET FILENAME
except FileNotFoundError:
    print("Error: 'traditional_meals.csv' not found. Please check your dataset filename.")
    meal_data = pd.DataFrame(columns=['Meal_Time','Meal_Name','Ingredients','Age','Diet_Type','Weight_kg','Height_cm','Calories_kcal','Warning'])


# --- Ganny's Logic: The Recommendation Function ---
def recommend_meal_for_user(user_message):
    """
    This function processes the user's request and returns a meal recommendation.
    ⚠️ Step 2: Replace this logic with your actual model and dataset interaction.
    """
    
    # ⚠️ Use your NLP model to understand the user's intent.
    # For now, we'll use a simple keyword search.
    user_message = user_message.lower()
    
    # If user asks for a meal
    if any(keyword in user_message for keyword in ['meal', 'eat', 'dinner', 'breakfast', 'lunch']):
        if not meal_data.empty:
            # For this example, we'll just pick a random meal
            # ⚠️ Replace this with your Content-Based Recommendation or K-Means clustering logic
            recommended_meal = random.choice(meal_data['meal'].tolist())
            return f"A fantastic choice for your {random.choice(['meal', 'lunch', 'dinner'])} is {recommended_meal}! It's a great option for healthy weight gain."
        else:
            return "Oh, kanna! My recipe book seems to be empty. Please make sure the dataset is loaded correctly."
            
    # ⚠️ If you're using Random Forest for warnings
    elif any(keyword in user_message for keyword in ['junk', 'soda', 'processed', 'fast food']):
        # ⚠️ Insert your warning logic here using your trained Random Forest model.
        return "Oh, my! It's best to stay away from that. For healthy weight gain, let's focus on traditional, nutritious food. What about a nice millet dosa instead?"
    
    # General default response
    else:
        return "Hmm, that's a good question! Remember to drink plenty of water and get enough rest. How can I help you with your meals today?"


# --- The API Endpoint ---
@app.route('/chatbot', methods=['POST'])
def chatbot_endpoint():
    try:
        data = request.json
        user_message = data.get('message')
        
        if user_message:
            # Pass the user's message to Ganny's logic
            bot_reply = recommend_meal_for_user(user_message)
            return jsonify({'reply': bot_reply})
        else:
            return jsonify({'error': 'No message provided'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # ⚠️ For deployment, you will not run this command.
    # The hosting service (like Render) will handle it.
    app.run(debug=True)