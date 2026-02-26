# web_app.py
import streamlit as st
import os
from edit_name import process_image

st.set_page_config(page_title="AI Image Editor", layout="centered")
st.title("🧠 AI Image Editor (Local & Free)")

uploaded = st.file_uploader("Upload image", type=["png", "jpg", "jpeg"])
prompt = st.text_area("Instruction", placeholder="Change name from XYZ to Rahul Sharma")

if uploaded:
    os.makedirs("inputs", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    input_path = f"inputs/{uploaded.name}"
    with open(input_path, "wb") as f:
        f.write(uploaded.read())

    old_name = None
    new_name = None

    if "change name" in prompt.lower():
        import re
        match = re.search(r"from (.*?) to (.*)", prompt, re.IGNORECASE)
        if match:
            old_name = match.group(1).strip()
            new_name = match.group(2).strip()

    if st.button("RUN AI"):
        out = process_image(
            input_path,
            prompt,
            old_name=old_name,
            new_name=new_name,
            output_path="outputs/result.png",
        )

        st.image(out, caption="Edited Image", use_container_width=True)
