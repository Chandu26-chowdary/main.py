import streamlit as st

st.title("simple streamlit app")
st.header("Hello World")
st.write("This is a simple Streamlit app.")

import random

# Curated classy color palette
colors = [
    "Royal Blue", "Emerald Green", "Crimson Red",
    "Gold", "Silver", "Violet", "Jet Black", "Pearl White"
]

# Accessories and hairstyles to match outlook
extras = {
    "male": {
        "tall_athletic": ["✔ Tailored blazer", "✔ Short textured hairstyle", "✔ Smart wristwatch"],
        "medium_slim": ["✔ Slim-fit trousers", "✔ Side-part hairstyle", "✔ Minimalist sneakers"],
        "short_stocky": ["✔ Structured jacket", "✔ Buzz cut", "✔ Leather belt"],
    },
    "female": {
        "petite_graceful": ["✔ Flowing scarf", "✔ Bun hairstyle", "✔ Elegant earrings"],
        "tall_curvy": ["✔ Statement necklace", "✔ Wavy hairstyle", "✔ High heels"],
        "medium_professional": ["✔ Blazer", "✔ Straight hair", "✔ Smart handbag"],
    }
}

# Outlook-based styling prompts
styles = {
    "male": {
        "tall_athletic": [
            "Futuristic cyberpunk suit with neon circuitry emphasizing shoulders",
            "Minimalist sm