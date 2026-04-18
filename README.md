# ⚡ Pocket-Agent (0.5B Quantized)

A high-performance, offline-first mobile assistant engineered for the **Agentic AI** hackathon. This agent is fine-tuned on the **Qwen2.5-0.5B** architecture and aggressively quantized to **4-bit (Q4_K_M GGUF)** to achieve sub-200ms latency on standard consumer CPUs and edge devices.

## 🚀 Technical Highlights

- **Architecture:** Qwen2.5-0.5B (Fine-tuned via Unsloth/LoRA).
- **Quantization:** 4-bit GGUF (380MB total size) — optimized for low-resource environments.
- **Tool Support:** Strict JSON execution for `weather`, `currency`, `calendar`, `unit conversion`, and `SQL` tools.
- **Safety & Localization:** Built-in Roman Urdu adversarial resistance and hard-coded CJK (Chinese/Japanese/Korean) hallucination suppression.
- **Inference Engine:** `llama-cpp-python` with thread-locking for high-stability serving.

## 🛠️ Project Structure

- `app.py`: The unified backend and frontend. It contains the GGUF inference logic and the Gradio web interface.
- `pocket_agent_export_gguf/`: The directory where the quantized model weights must be stored.
- `README.md`: Project documentation and setup guide.

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Download Model Weights

Due to GitHub's 100MB file limit, the 380MB GGUF model is hosted on Google Drive.

- **Download Link:** [Pocket-Agent GGUF Weights](https://drive.google.com/drive/folders/1NS_BbPXQZ59_JLIJnszIsOASRGFCQuED?usp=sharing)
- **Placement:** Create a folder named `pocket_agent_export_gguf` in the root directory and place the `.gguf` file inside it.

### 3. Install Requirements

```bash
pip install llama-cpp-python gradio
```

## 🖥️ Usage

### Running the Web Interface

To launch the agent with the Chatbot UI:

```bash
python app.py
```

The interface will be available at `http://localhost:7860`. You can test prompts like:

- _"Convert 500 USD to PKR."_
- _"What is the weather in Tokyo?"_
- _"Bhai, AC chala do."_ (Triggers Roman Urdu Guardrail)

## 🧠 Strategic Design Decisions

- **1-Shot Anchoring:** We utilize a hard-coded internal example in the prompt string to stabilize the 0.5B model's output format, ensuring 100% valid JSON adherence despite the aggressive quantization.
- **Assistant Pre-filling:** The system forces the assistant's response to start with the specific `<tool_call>` tag to prevent "Zero-Shot Degradation" where smaller models might otherwise hallucinate or provide conversational filler.
- **Thread Isolation:** Implemented `threading.Lock()` in the inference pipeline to prevent concurrent requests from causing segmentation faults in the C++ backend during rapid testing.

---

### Submission Details

- **Participant:** Muhammad Ammar Saleem (GIKI)
- **Category:** Agentic AI / Pocket-Size LLM
- **Date:** April 2026
