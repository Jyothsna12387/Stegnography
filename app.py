import streamlit as st
import os
import shutil
from modules.stegnography import hide_character, retrieve_character
from modules.text_to_speech import speak

st.title("Image Steganography")

# Create images folder if not exists
if not os.path.exists("images"):
    os.mkdir("images")

uploaded_file = st.file_uploader("Select an Image", type=["png", "jpg", "jpeg"])

char = st.text_input("Enter a single character to hide (ASCII only)")

# Validation
if char:
    if len(char) != 1:
        st.warning("Please enter only ONE character")
    elif ord(char) > 255:
        st.warning("Emojis and Unicode characters are not supported. Use letters, numbers or symbols.")

if uploaded_file:
    file_path = "images/input.png"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("Image uploaded successfully")

col1, col2 = st.columns(2)

with col1:
    if st.button("Hide Character"):
        if not uploaded_file or not char:
            st.error("Please upload image and enter a character")
        else:
            hide_character("images/input.png", char[0])
            st.success("Character hidden successfully")
            st.image("images/stego.png", caption="Stego Image")

with col2:
    if st.button("Retrieve Character"):
        try:
            hidden_char = retrieve_character()
            st.success(f"Hidden Character: {hidden_char}")
            speak(hidden_char)
        except:
            st.error("First hide a character before retrieving")

