import streamlit as st
import openai
import os
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="Album Cover Generator")

st.title("Album Cover Generator")
st.write("Enter your Album details and get an Album Cover instantly.")

idea = st.text_input("Describe your Album",
                    placeholder="e.g. A nostalgic lofi album with rainy night vibes")

# Generate Album Names 
if st.button("Generate Album Names ") and idea:
    with st.spinner("Generating ..."):
        prompt = f"Suggest 5 creative, catchy, and relevant album names for the following Album:\n\n{idea}"
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a creative album creator."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.8,
                max_tokens=100
            )
            st.session_state.album_names = response.choices[0].message.content.strip(
            )
            # st.success("Here are some album name ideas:")
            # st.write(st.session_state.album_names)
        except Exception as e:
            st.error(f"An error occurred: {e}")

# Album Names & Taglines Section
if idea and 'album_names' in st.session_state:
    st.markdown("---")
    st.subheader("📝 Choose an Album Name")

    # Let user pick one of the generated names
    album_names_list = [
        name.strip() for name in st.session_state.album_names.split("\n") if name.strip()]
    selected_name = st.selectbox(
        "Pick an album name :", album_names_list, key="tagline_select")
    st.session_state.selected_name = selected_name

    if st.button("Choose...") and selected_name:
        with st.spinner("Writing appropriate taglines..."):
            tagline_prompt = f"Write 3 short, matching taglines for an album named '{selected_name}'. Make sure they align with this idea: {idea}"
            try:
                tagline_response = openai.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system",
                            "content": "You are a creative album cover generator."},
                        {"role": "user", "content": tagline_prompt}
                    ],
                    temperature=1.0,
                )
                taglines = tagline_response.choices[0].message.content
                st.success("Here are your tagline options:")
                st.write(taglines)
            except Exception as e:
                st.error(f"Error: {e}")

# Album Cover Section
if idea and 'selected_name' in st.session_state and st.session_state.selected_name:
    st.markdown("---")
    st.subheader("🎨 Generate an Album cover with AI")
    cover_style = st.text_input(
        "Describe your cover style (e.g., minimalist, colorful, 3D)", "minimalist, modern")
    if st.button("Generate Album Cover"):
        with st.spinner("Designing your album cover..."):
            image_prompt = f"Please create a detailed image prompt for an album cover design. The album is titled '{st.session_state.selected_name}', and I would like the design to embody the style of {cover_style}. The concept behind the album, which should be visually represented in the artwork without any text, is as follows: {idea}."
            try:
                dalle_response = openai.images.generate(
                    prompt=image_prompt,
                    n=1,
                    size="512x512"
                )
                image_url = dalle_response.data[0].url
                st.image(image_url, caption="AI-Generated Cover")
            except Exception as e:
                st.error(f"Cover generation failed: {e}")