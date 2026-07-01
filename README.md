# MS Foundry Image & Video Generation

A Streamlit app that generates images and videos using Azure AI Foundry / Microsoft Foundry model endpoints.

## Features

- Generate images with configurable size and quality
- Generate videos with configurable resolution and duration
- Uses Azure credentials and environment-based configuration

## Project Structure

- `msfoundry_image_video_app.py` - application entry point
- `config.py` - environment variable handling
- `services.py` - image/video generation logic
- `ui.py` - Streamlit user interface

## Prerequisites

- Python 3.9+
- Azure credentials configured for `DefaultAzureCredential`
- Required environment variables:

```bash
FOUNDRY_PROJECT_ENDPOINT=
IMAGE_DEPLOYMENT_NAME=
VIDEO_ENDPOINT=
VIDEO_DEPLOYMENT_NAME=
VIDEO_API_KEY=
IMAGE_API_KEY=optional
```

## Installation

```bash
pip install streamlit requests azure-identity azure-ai-projects python-dotenv
```

## Run the App

```bash
streamlit run msfoundry_image_video_app.py
```

## Notes

- If `IMAGE_API_KEY` is not set, the app will try to reuse `VIDEO_API_KEY` for image generation.
- Image dimensions must be multiples of 16 and within the supported range.
