import pandas as pd
import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_BASE_URL = os.getenv("API_BASE_URL")

def get_categories():
    response = requests.get(f"{API_BASE_URL}/categories")
    return response.json()

def get_recipes(cuisine: str = None, difficulty: str = None):
    params = {}
    if cuisine:
        params['cuisine'] = cuisine
    if difficulty:
        params['difficulty'] = difficulty

    response = requests

st.title("Online Recipe Book")

menu = ["Dashboard", "Manage Recipes", "Manage Categories"]
selected_menu = st.sidebar.selectbox("Menu", menu)

if selected_menu == "Dashboard":
    st.header("Dashboard")

    st.subheader("Recipes")
    recipe_list = get_recipes()
    if recipe_list:
        df_recipes = pd.DataFrame(recipe_list)

    st.subheader("Categories")
    category_list = get_categories()

    if category_list:
        df_categories = pd.DataFrame(category_list)
        st.dataframe(df_categories)

        if 'id' in df_categories.columns:
            df_categories = df_categories.drop(columns=['id'])

        df_categories.reset_index(drop=True, inplace=True)
        df_categories.index += 1
        st.dataframe(df_categories)
    else:
        st.info("No categories found")


