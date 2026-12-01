
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from pathlib import Path
import os
import tensorflow as tf
import numpy as np
import io

from backend.services.recommendation_service import recommend_products


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Initialize FastAPI
app = FastAPI(title="AI Skincare Recommendation API")


# Allow local development and the deployed Vercel frontend.
# FRONTEND_ORIGINS may contain one or more comma-separated custom origins.
# Allow local development and deployed Vercel frontends
frontend_origins = [
    origin.strip()
    for origin in os.getenv("FRONTEND_ORIGINS", "").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "https://ai-skincare-recommendatione.vercel.app",
        "https://dermacare-alpha.vercel.app",
        *frontend_origins,
    ],
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Load the trained skin-concern model
MODEL_PATH = PROJECT_ROOT / "ml" / "models" / "skin_concern_model.keras"

model = tf.keras.models.load_model(MODEL_PATH)


# Keep the class order used by the trained model
class_names = [
    "Redness",
    "dark spots",
    "darkcircles",
    "inflammatory acne",
    "non inflammatory acne",
    "pigmentation",
    "pores",
    "wrinkles",
]


@app.get("/")
def home():
    return {"message": "AI Skincare API is running"}


@app.post("/predict")
async def predict_skin(image: UploadFile = File(...)):

    # Validate image type
    allowed_types = [
        "image/jpeg",
        "image/png",
        "image/webp",
        "image/bmp",
    ]

    if image.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail="Please upload a supported image file.",
        )

    try:
        # Read the uploaded image
        contents = await image.read()

        # Limit image size to 10 MB
        if len(contents) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Image must be 10 MB or smaller.",
            )

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="The uploaded image is empty.",
            )

        # Preprocess image for the trained model
        with Image.open(io.BytesIO(contents)) as img:
            img = img.convert("RGB").resize((224, 224))
            array = np.array(img, dtype=np.float32) / 255.0

        # Predict skin concern
        predictions = model.predict(
            np.expand_dims(array, axis=0),
            verbose=0,
        )[0]

        # Find the highest-probability class
        index = int(np.argmax(predictions))
        predicted_concern = class_names[index]
        confidence = float(predictions[index])

        # Find matching skincare products
        products = recommend_products(
            predicted_concern,
            limit=5,
        )

        # Return prediction and product recommendations
        return {
            "predicted_concern": predicted_concern,
            "confidence": round(confidence, 4),
            "recommended_products": products,
            "disclaimer": (
                "This is an AI estimate of a visible skin concern, "
                "not a medical diagnosis. Product matches are based "
                "on ingredient text and are not medical advice."
            ),
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not process this image or generate recommendations.",
        )
