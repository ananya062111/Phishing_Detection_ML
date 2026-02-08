# Phishing Detection ML

A machine learning project to detect phishing websites using Random Forest classifier.

## Features
- Random Forest classification model
- 96.7% accuracy on test data
- Web interface using Flask
- Feature extraction from URLs

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/Phishing-Detection-ML.git
cd Phishing-Detection-ML
```

2. Create and activate virtual environment:
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # On Windows
source venv/bin/activate      # On Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Train the Model
```bash
python train_model.py
```

### Run the Web Application
```bash
python app.py
```

Then open your browser and navigate to `http://127.0.0.1:5000`

## Project Structure
```
Phishing-Detection-ML/
├── dataset/
│   └── phishing.csv      # Training dataset
├── templates/
│   └── index.html        # Web interface
├── app.py                # Flask web application
├── train_model.py        # Model training script
├── feature_extraction.py # Feature extraction utilities
├── model.pkl             # Trained model
└── requirements.txt      # Python dependencies
```

## Model Performance
- **Accuracy:** 96.70%
- **True Positives:** 1229
- **True Negatives:** 909
- **False Positives:** 47
- **False Negatives:** 26

## License
MIT License
