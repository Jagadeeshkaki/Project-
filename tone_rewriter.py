import torch
from transformers import pipeline
import os
os.environ["HF_API_TOKEN"] = "HF_API_TOKEN"


# Only load dotenv in main file to avoid multiple loads

hf_token = os.getenv("HF_API_TOKEN")

if not hf_token:
    raise EnvironmentError("HF_API_TOKEN not found in environment.")

# Create the text generation pipeline using the correct parameter
generator = pipeline(
    "text-generation",
    model="ibm-granite/granite-3.3-2b-base",
    device=-1  # CPU; use 0 for GPU
)

def rewrite_text_with_tone(input_text, tone):
    prompt = (
        f"Please rewrite the following text in a {tone} tone:\n\n"
        f"{input_text}\n"
    )
    try:
        result = generator(prompt, max_length=300, do_sample=True, temperature=0.7, truncation=True)
        rewritten_text = result[0]['generated_text'].strip()  # Adjusted to directly use the output
        return rewritten_text
    except Exception as e:
        return f"Error during text generation: {e}"

