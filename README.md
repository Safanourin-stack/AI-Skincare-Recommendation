
## Objectives

- To develop an AI-based facial skin concern classification system.
- To identify visible skin concerns using deep learning.
- To recommend skincare products based on relevant ingredients.
- To provide ingredient information to help users understand product composition.
- To develop a simple and user-friendly web application.

## Skin Concerns Supported

The trained model identifies eight categories:

1. Redness
2. Dark spots
3. Dark circles
4. Inflammatory acne
5. Non-inflammatory acne
6. Pigmentation
7. Pores
8. Wrinkles

## Technologies Used

| Component | Technology |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow / Keras |
| Pre-trained Model | MobileNetV2 |
| Image Processing | Pillow, NumPy |
| Backend | FastAPI |
| Frontend | React.js |
| Development Tool | Visual Studio Code |
| Version Control | Git and GitHub |

## Dataset Information

The project uses facial skin images for training and evaluation.

- Total facial images: 4,833
- Number of skin concern categories: 8
- Image size: 224 × 224 pixels
- Image format: RGB
- Data split: Training, validation, and testing

Additional datasets are used for skincare product information, ingredient information, and product interactions.

## Deep Learning Model

The project uses MobileNetV2 with ImageNet pretrained weights.

The model architecture includes:

- MobileNetV2 feature extraction
- Global Average Pooling
- Dropout layer
- Dense output layer with 8 classes
- Softmax activation

The model was trained for 5 epochs.

### Model Evaluation

The trained model achieved approximately **87% test accuracy**.

| Metric | Score |
|---|---:|
| Accuracy | 87% |
| Macro Average Precision | 0.87 |
| Macro Average Recall | 0.87 |
| Macro Average F1-score | 0.87 |

## Product Recommendation System

After predicting a skin concern, the system recommends relevant skincare products using ingredient keyword matching.

The recommendation process considers:

- Predicted skin concern
- Relevant ingredient keywords
- Product ingredient information
- Product price in INR
- Ingredient details and available flags

The system also displays ingredient information such as function, active ingredient status, fragrance flag, and other available ingredient properties.

**Note:** Product recommendations are based on ingredient text matching. They are not generated using collaborative filtering.

## System Workflow

1. User uploads a facial image.
2. The image is validated and preprocessed.
3. The trained MobileNetV2 model predicts a skin concern.
4. The prediction and confidence score are returned by the FastAPI backend.
5. The recommendation service finds products matching relevant ingredient keywords.
6. Recommended products and available ingredient information are displayed on the React frontend.

## Project Structure

```text
AI-Skincare-Recommendation/
│
├── backend/
│   ├── main.py
│   └── services/
│       └── recommendation_service.py
│
├── data/
│   ├── raw/
│   └── products/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── ml/
│   ├── models/
│   │   └── skin_concern_model.keras
│   ├── evaluation/
│   ├── notebooks/
│   └── preprocessing/
│
├── .gitignore
└── README.md
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Safanourin-stack/AI-Skincare-Recommendation.git
cd AI-Skincare-Recommendation
```

### 2. Set up the Python environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
venv\Scripts\activate
```

Install the required backend packages:

```bash
pip install tensorflow fastapi uvicorn python-multipart pillow numpy pandas
```

### 3. Run the FastAPI backend

From the project root directory:

```bash
python -m uvicorn backend.main:app --reload
```

Backend address:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 4. Run the React frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local frontend address displayed in the terminal, usually:

`http://localhost:5173`

## Limitations

- The model identifies predefined visible skin concern categories only.
- Predictions depend on image quality, lighting, and facial image characteristics.
- Product recommendations are based on ingredient keyword matching.
- Ingredient information may be incomplete when dataset values are unavailable.
- The system does not provide medical diagnosis or replace professional dermatological advice.

## Future Enhancements

- Improve classification accuracy using additional training data.
- Enhance product recommendation methods.
- Add more skin concern categories.
- Improve ingredient safety and compatibility analysis.
- Deploy the application for public access.

## Disclaimer

This application is developed for educational and research purposes. AI predictions are estimates of visible skin concerns and are not medical diagnoses. Product recommendations are informational and should not be considered medical advice.

## Author

**SAFA NOURIN P.K**

PG Diploma in Data Science and Analytics  
Department of Computer Science  
University of Calicut

Academic Year: 2025–2026

## GitHub Repository

[AI-Skincare-Recommendation](https://github.com/Safanourin-stack/AI-Skincare-Recommendation)

:::Save it on GitHub
1. Paste the content into the editor.
2. Click the green Commit changes... button at the top right.
3. Keep the suggested commit message.
4. Click Commit changes again.
