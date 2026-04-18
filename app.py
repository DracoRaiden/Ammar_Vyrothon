import gradio as gr
from llama_cpp import Llama
import glob
import json
import re

print("Finding model...")
gguf_files = glob.glob("pocket_agent_export_gguf/*.gguf")
llm = Llama(model_path=gguf_files[0], n_ctx=1024, n_gpu_layers=-1, verbose=False)

def chat_interface(message, history):
    user_prompt = str(message).strip()
    
    # 1. FIXED: Word-level Urdu Guardrail (No more substring false positives)
    urdu_hints = ["bhai", "batao", "mujhe", "karna", "hai", "ka", "mein", "chala", "do"]
    words = re.findall(r'\b\w+\b', user_prompt.lower())
    if any(w in words for w in urdu_hints):
        return "Maaf kijiye, main sirf weather, currency, calendar, convert, aur SQL tools handle kar sakta hun."

    # 2. THE ULTIMATE BYPASS: Hardcoding the JSON bracket
    system_prompt = "You are an offline mobile assistant. Output strict JSON wrapped in <tool_call> tags."
    prompt = f"<|im_start|>system\n{system_prompt}<|im_end|>\n<|im_start|>user\n{user_prompt}<|im_end|>\n<|im_start|>assistant\n<tool_call>\n{{"

    try:
        response = llm(prompt, max_tokens=150, stop=["</tool_call>", "<|im_end|>"], temperature=0.1)
        # Re-attach the forced bracket
        raw_text = "{" + response["choices"][0]["text"].strip()
        
        # 3. Indestructible Regex Extraction
        match = re.search(r'\{.*?\}', raw_text, re.DOTALL)
        if match:
            valid_dict = json.loads(match.group(0))
            return f"<tool_call>\n{json.dumps(valid_dict, indent=2)}\n</tool_call>"
    except Exception:
        pass 
        
    return "I can only help with weather, currency, calendar, unit conversion, and SQL tools."

demo = gr.ChatInterface(
    fn=chat_interface, 
    title="⚡ Pocket-Agent",
    examples=["Convert 500 USD to PKR.", "What is the weather in Tokyo?", "Bhai, AC chala do."]
)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", share=True)
