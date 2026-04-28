# Compare LLMs

Compare the performance of different Large Language Models (LLMs) using the OpenAI, Gemini, and Anthropic APIs. This tool provides a convenient interface for running the same set of prompts against multiple models and benchmarking their responses for quality, cost, and token usage.

## 🚩 Features

- **Side-by-side LLM response comparison**: Quickly compare answers from OpenAI (GPT), Gemini, and Anthropic (Claude/Haiku/Opus) models for any set of prompts.
- **Supports major APIs**: Integrates out-of-the-box with OpenAI, Google Gemini, and Anthropic APIs (API keys required).
- **Token & cost tracking**: See total tokens used and estimated cost per prompt/model.
- **Tabular output**: Results can be exported or viewed as pandas DataFrames for further analysis.
- **Simple CLI workflow**: Easy to run from terminal with minimal setup.

## 🛠️ Requirements

- Python 3.8+
- API keys for your desired models
- See [`requirements.txt`](requirements.txt) for dependencies:
  - pandas
  - openai
  - anthropic
  - google-generativeai
  - dotenv

## 💾 Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/r123singh/compare-llms.git
   cd compare-llms
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**

   Create a `.env` file in the root directory and add your API keys:

   ```
   OPENAI_API_KEY=your-openai-api-key
   ANTHROPIC_API_KEY=your-anthropic-api-key
   GEMINI_API_KEY=your-gemini-api-key
   ```

   (Only include keys for models you want to use—others can be omitted.)

## 🚀 Usage

Run the comparison script with your set of prompts.

Example:
```python
from compare_llms import compare_llms

prompts = [
  "What is the capital of France?",
  "Write a Python function for bubble sort.",
  "Summarize the benefits of renewable energy."
]

results = compare_llms(prompts)
print(results)
```

Or run as a script:
```bash
python run_compare.py --prompts prompts.txt
```
- `prompts.txt` should have one prompt per line.

### Arguments

- `--models openai,gemini,anthropic` (comma-separated, default: all supported)
- `--output results.csv` (optional: export to CSV)
- `--max-tokens 1024` (default: model default)

## 📊 Output

- Token usage per prompt/model
- Estimated costs (based on API pricing)
- Responses table (prompt, LLM name, output)
- Save as CSV for analysis

## 📝 Example Output

| Prompt                                    | OpenAI (GPT-4) | Gemini (Pro) | Anthropic (Claude 3) |
|--------------------------------------------|----------------|--------------|----------------------|
| What is the capital of France?             | Paris          | Paris        | Paris                |
| Write a Python function for bubble sort.   | def bubble...  | def bubble...| def bubble...        |
| Summarize the benefits of renewable energy.| Renewable...   | Renewable... | ...                  |

*(actual output may vary)*

## 📂 Project Structure

```
compare-llms/
├── compare_llms.py       # Main code for running comparisons
├── run_compare.py        # CLI interface
├── requirements.txt
├── .env.example
├── README.md
```

## 🚧 Roadmap

- Add support for more LLM providers (e.g., Cohere, Mistral)
- Add web UI for interactive comparison
- Add evaluation metrics (factuality, completeness)
- Add automated unit tests

## 📝 License

MIT License

---

**Created by [r123singh](https://github.com/r123singh).**