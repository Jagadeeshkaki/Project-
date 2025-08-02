import os
from huggingface_hub import InferenceClient

# Ensure token is set
hf_token = os.getenv("HF_API_TOKEN")
if not hf_token:
    raise EnvironmentError("HF_API_TOKEN not found in environment.")

# ✅ Use a model that supports Inference API
tts = InferenceClient(
    model="espnet/kan-bayashi_ljspeech_vits",  # ✅ Works!
    token=hf_token,
    timeout=60  # seconds (some models take time to load)
)

def generate_audio(text, filename="output.wav"):
    try:
        print(f"🔤 Generating speech for: '{text}'")
        audio_bytes = tts.text_to_speech(text)  # ✅ This will now work

        with open(filename, "wb") as f:
            f.write(audio_bytes)

        print(f"✅ Audio saved to: {filename}")
        return filename

    except Exception as e:
        # Better error logging
        error_msg = f"❌ Error during audio generation: {type(e).__name__}: {e}"
        print(error_msg)
        return error_msg

# Example usage
if __name__ == "__main__":
    text_input = "Hello, I can speak now using a working TTS model."
    output_file = generate_audio(text_input)
    print(f"Result: {output_file}")