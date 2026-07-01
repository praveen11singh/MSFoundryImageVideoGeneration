import base64
import os
import time

import requests
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient
import streamlit as st


@st.cache_resource
def get_openai_client():
    project = AIProjectClient(
        endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"],
        credential=DefaultAzureCredential(),
    )
    return project.get_openai_client()


def validate_gpt_image_2_size(width: int, height: int):
    if width % 16 != 0 or height % 16 != 0:
        raise ValueError("Width and height must each be a multiple of 16.")

    aspect = max(width, height) / min(width, height)
    if aspect > 3:
        raise ValueError("Aspect ratio must be between 1:3 and 3:1.")

    pixels = width * height
    if not (655_360 <= pixels <= 8_294_400):
        raise ValueError("Total pixel count must be between 655,360 and 8,294,400.")


def generate_image(prompt: str, width: int, height: int, quality: str, output_format: str) -> bytes:
    validate_gpt_image_2_size(width, height)

    endpoint = os.environ.get("IMAGE_ENDPOINT", os.environ["VIDEO_ENDPOINT"]).rstrip("/")
    api_key = os.environ.get("IMAGE_API_KEY", os.environ.get("VIDEO_API_KEY", ""))
    deployment = os.environ["IMAGE_DEPLOYMENT_NAME"]
    api_version = "preview"

    url = f"{endpoint}/openai/v1/images/generations?api-version={api_version}"
    headers = {"Api-Key": api_key, "Content-Type": "application/json"}
    payload = {
        "model": deployment,
        "prompt": prompt,
        "size": f"{width}x{height}",
        "quality": quality,
        "output_format": output_format,
        "n": 1,
    }

    resp = requests.post(url, headers=headers, json=payload)
    resp.raise_for_status()
    result = resp.json()
    return base64.b64decode(result["data"][0]["b64_json"])


def generate_video(prompt: str, width: int, height: int, n_seconds: int, progress_cb=None) -> bytes:
    endpoint = os.environ["VIDEO_ENDPOINT"].rstrip("/")
    deployment = os.environ["VIDEO_DEPLOYMENT_NAME"]
    api_key = os.environ["VIDEO_API_KEY"]
    api_version = "preview"
    headers = {"Api-Key": api_key, "Content-Type": "application/json"}

    create_url = f"{endpoint}/openai/v1/videos?api-version={api_version}"
    payload = {
        "model": deployment,
        "prompt": prompt,
        "size": f"{width}x{height}",
        "seconds": str(n_seconds),
    }
    resp = requests.post(create_url, headers=headers, json=payload)
    if not resp.ok:
        raise RuntimeError(f"Video job creation failed ({resp.status_code}): {resp.text}")
    job = resp.json()
    video_id = job["id"]

    status_url = f"{endpoint}/openai/v1/videos/{video_id}?api-version={api_version}"
    while True:
        resp = requests.get(status_url, headers=headers)
        if not resp.ok:
            raise RuntimeError(f"Video status check failed ({resp.status_code}): {resp.text}")
        job = resp.json()
        status = job["status"]
        if progress_cb:
            progress_cb(status)

        if status == "completed":
            break
        if status == "failed":
            raise RuntimeError(f"Video generation failed: {job.get('failure_reason', job)}")
        time.sleep(5)

    content_url = f"{endpoint}/openai/v1/videos/{video_id}/content?api-version={api_version}"
    r = requests.get(content_url, headers=headers)
    if not r.ok:
        raise RuntimeError(f"Video download failed ({r.status_code}): {r.text}")
    return r.content
