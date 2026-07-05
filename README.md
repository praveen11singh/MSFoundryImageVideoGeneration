# MS Foundry Image & Video Generation

A [Streamlit](https://streamlit.io/) app that generates images and videos using **Azure AI Foundry / Microsoft Foundry** model endpoints.

## Features

- 🖼️ Generate images with configurable size and quality
- 🎬 Generate videos with configurable resolution and duration
- 🔐 Uses Azure credentials (`DefaultAzureCredential`) and environment-based configuration
- ⚡ Simple, single-page Streamlit UI for quick experimentation

## Project Structure

```
.
├── msfoundry_image_video_app.py   # Application entry point
├── config.py                       # Environment variable handling
├── services.py                     # Image/video generation logic
├── ui.py                           # Streamlit user interface
├── requirements.txt                # Python dependencies
└── __init__.py
```

## Prerequisites

- Python 3.9+
- Azure credentials configured for [`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential)
- Access to a Microsoft Foundry / Azure AI Foundry project with image and/or video generation model deployments
- The following environment variables:

| Variable | Required | Description |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT` | Yes | Your Azure AI Foundry project endpoint |
| `IMAGE_DEPLOYMENT_NAME` | Yes | Deployment name of the image generation model |
| `VIDEO_ENDPOINT` | Yes | Endpoint for the video generation model |
| `VIDEO_DEPLOYMENT_NAME` | Yes | Deployment name of the video generation model |
| `VIDEO_API_KEY` | Yes | API key for the video generation endpoint |
| `IMAGE_API_KEY` | No | API key for image generation (falls back to `VIDEO_API_KEY` if not set) |

You can define these in a `.env` file at the project root:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<your-foundry-resource>.services.ai.azure.com
IMAGE_DEPLOYMENT_NAME=<image-model-deployment-name>
VIDEO_ENDPOINT=https://<your-video-resource-endpoint>
VIDEO_DEPLOYMENT_NAME=<video-model-deployment-name>
VIDEO_API_KEY=<your-video-api-key>
IMAGE_API_KEY=<optional-image-api-key>
```

## Installation

Clone the repo and install the dependencies:

```bash
git clone https://github.com/praveen11singh/MSFoundryImageVideoGeneration.git
cd MSFoundryImageVideoGeneration
pip install -r requirements.txt
```

Or install the core packages directly:

```bash
pip install streamlit requests azure-identity azure-ai-projects python-dotenv
```

## Usage

Run the Streamlit app:

```bash
streamlit run msfoundry_image_video_app.py
```

Then open the local URL Streamlit prints in your terminal (typically `http://localhost:8501`), enter a prompt, choose your generation settings, and generate images or videos directly from the browser.

## Notes

- If `IMAGE_API_KEY` is not set, the app will try to reuse `VIDEO_API_KEY` for image generation.
- Image dimensions must be multiples of 16 and within the model's supported range.
- Make sure your Azure identity has the appropriate role assignments (e.g., Cognitive Services User) on the target Foundry resources before running the app.

## Contributing

Issues and pull requests are welcome. If you spot a bug or have an idea for an improvement, feel free to open an issue.

## License

No license has been specified for this repository. Please check with the repository owner before reuse.
