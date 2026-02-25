# BrandCraft

BrandCraft is a minimal, cinematic Streamlit app that generates brand materials using the Gemini API.

Features:
- Cinematic black-and-white intro merging "Brand" and "Craft" with auto-scroll
- Input for business idea + location
- Live previews for Logo, Website, Tagline, Ads, Supply Chain (AI-generated)
- Full brand generation on Launch (Shop names, taglines, ads, logos, website suggestions, supply chain, price estimation)
- PDF export of the generated summary

Requirements
- Python 3.8+
- Install dependencies:

```bash
pip install -r requirements.txt
```

Gemini API setup
1. Obtain a Gemini API key and endpoint (this app expects a single HTTP endpoint that accepts JSON with a `prompt` field and returns JSON with generated text). Set two environment variables:

On Windows (PowerShell):

```powershell
$env:GEMINI_API_KEY = 'YOUR_KEY'
$env:GEMINI_ENDPOINT = 'https://your-gemini-endpoint/v1/generate'
```

On macOS / Linux:

```bash
export GEMINI_API_KEY='YOUR_KEY'
export GEMINI_ENDPOINT='https://your-gemini-endpoint/v1/generate'
```

2. Run the app locally:

```bash
streamlit run app.py
```

Notes
- The `gemini_client.py` wrapper expects a simple endpoint that accepts JSON {"prompt":..., "max_output_tokens":...}. If your provider's API shape differs, update `gemini_client.call_gemini` to match.
- PDF output is generated via `fpdf` for portability.
- The cinematic intro uses inline JS and CSS via Streamlit's components HTML. If your environment blocks inline JS, the intro may not animate.

If you'd like, I can adapt the Gemini client to a specific official SDK or endpoint you provide.
