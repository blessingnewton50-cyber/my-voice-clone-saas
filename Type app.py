import streamlit as st
from elevenlabs.client import ElevenLabs
import os

# 1. Setup & Security
# This looks for the 'Secret' key we will add to Streamlit in the next step
try:
    api_key = st.secrets["ELEVEN_API_KEY"]
    client = ElevenLabs(api_key=api_key)
except Exception:
    st.error("🔑 API Key not found. Please add 'ELEVEN_API_KEY' to your Streamlit Secrets.")
    st.stop()

# 2. Page Interface
st.set_page_config(page_title="Instant Voice Clone", page_icon="🎙️")
st.title("🎙️ My AI Voice Clone SaaS")
st.markdown("### Turn a 1-minute recording into a digital twin.")

# 3. User Inputs
with st.container():
    voice_name = st.text_input("Step 1: Name your new voice (e.g., 'My Digital Twin')")
    uploaded_file = st.file_uploader("Step 2: Upload a clear 1-minute audio sample", type=["mp3", "wav"])

st.divider()

# 4. The Magic Logic
if st.button("🚀 Clone & Create Voice"):
    if not voice_name or not uploaded_file:
        st.warning("Please provide a name and an audio file first!")
    else:
        with st.spinner("Processing... ElevenLabs is building your clone now."):
            try:
                # This sends the file to the AI
                new_voice = client.clone(
                    name=voice_name,
                    description="Cloned via my mobile SaaS app.",
                    files=[uploaded_file],
                )
                st.success(f"✅ Success! '{voice_name}' has been added to your library.")
                
                # Store the voice ID in a temporary 'session' so we can use it below
                st.session_state['voice_id'] = new_voice.voice_id
                
            except Exception as e:
                st.error(f"Something went wrong: {e}")

# 5. Testing the Clone
if 'voice_id' in st.session_state:
    st.subheader("Step 3: Test your clone")
    test_text = st.text_area("What should your clone say?", "Hello! I am your new digital twin. I sound exactly like you!")
    
    if st.button("Speak!"):
        with st.spinner("Generating audio..."):
            try:
                audio_gen = client.generate(
                    text=test_text,
                    voice=st.session_state['voice_id'],
                    model="eleven_multilingual_v2"
                )
                # Convert the generator to bytes for the player
                audio_bytes = b"".join(list(audio_gen))
                st.audio(audio_bytes, format="audio/mp3")
            except Exception as e:
                st.error(f"Generation error: {e}")
