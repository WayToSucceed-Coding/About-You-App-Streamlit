import streamlit as st

st.set_page_config(page_title=" About You",page_icon="👤")

st.title("Help us to know you better")

st.markdown("""
**Welcome!** 👋  
*Before we start, here are a few things we’re curious about:*  
- **Who you are** 🧍
- **What you love** ❤️
- **What you dream about** 🌟
""")

st.header("Your Basic Info")
name = st.text_input("What's your name?")
age = st.number_input("How old are you?", min_value=0, max_value=120)

st.header("Your Favourites")
fav_color =st.color_picker("What is your favorite color?")
fav_food = st.text_input("What is your favorite food?")

st.header("Your Dreams")
dream = st.text_input("If you could achieve one big dream, what would it be?")

st.subheader("Your Summary")

if name and age and fav_color and fav_food and dream:
    st.write(f"**Name:** {name}")
    st.write(f"**Age:** {age}")
    st.write(f"**Favourite Color:** {fav_color}")
    st.write(f"**Favourite Food:** {fav_food}")
    st.write(f"**Big Dream:** {dream}")
else:
    st.write("*Fill out all fields to see your summary here.*")







