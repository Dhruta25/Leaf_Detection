# 🍅 Tomato Leaf Disease Detection

A deep learning-powered web application that identifies diseases in tomato plants from leaf images. Built with TensorFlow, FastAPI, and Streamlit, this project helps farmers and gardeners diagnose plant health issues quickly and accurately.

![Project Banner](https://img.shields.io/badge/TensorFlow-2.x-orange) ![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green) ![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red) ![Python](https://img.shields.io/badge/Python-3.11+-blue) ![Docker](https://img.shields.io/badge/Docker-Ready-blue)

## 📋 Overview

This project uses a Convolutional Neural Network (CNN) based on the VGG16 architecture to classify tomato leaf diseases. The model can identify **10 different classes** of tomato plant conditions, including various diseases and healthy leaves.

The application features a modern Streamlit frontend and a robust FastAPI backend, providing users with an intuitive interface to upload tomato leaf images and receive instant predictions about potential diseases with confidence scores.

## ✨ Features

- **Multi-class Classification**: Identifies 10 different tomato plant conditions
- **High Accuracy**: Achieves 91.6% validation accuracy
- **Modern UI**: Beautiful Streamlit interface with drag-and-drop functionality
- **RESTful API**: FastAPI backend for easy integration
- **Real-time Predictions**: Instant disease diagnosis with confidence scores
- **Transfer Learning**: Built on pre-trained VGG16 for better performance
- **Docker Support**: Fully containerized for easy deployment

## 🎯 Disease Classes

The model can detect the following conditions:

1. Bacterial Spot
2. Early Blight
3. Late Blight
4. Leaf Mold
5. Septoria Leaf Spot
6. Spider Mites (Two-spotted spider mite)
7. Target Spot
8. Tomato Yellow Leaf Curl Virus
9. Tomato Mosaic Virus
10. Healthy

## 🚀 Getting Started

### Prerequisites
```bash
Python 3.11 or higher
pip (Python package manager)
# OR
Docker (for containerized deployment)
```

### Installation

#### Option 1: Local Setup

1. **Clone the repository**
```bash
   git clone https://github.com/Dhruta25/Tomato_leaf.git
   cd Tomato_leaf
```

2. **Install dependencies**
```bash
   pip install -r requirements.txt
```

3. **Ensure the model is present**
   
   The trained model (`model.h5` or `model.keras`) should be placed in the project root directory.

4. **Run the FastAPI backend**
```bash
   uvicorn main:app --host 0.0.0.0 --port 8000
```

5. **Run the Streamlit frontend (in a new terminal)**
```bash
   streamlit run frontend.py --server.port=8501 --server.address=0.0.0.0
```

6. **Access the application**
   - Frontend (Streamlit): `http://localhost:8501`
   - API Documentation (Swagger): `http://localhost:8000/docs`

#### Option 2: Docker Setup 🐳 (Recommended)

1. **Clone the repository**
```bash
   git clone https://github.com/Dhruta25/Tomato_leaf.git
   cd Tomato_leaf
```

2. **Build the Docker image**
```bash
   docker build -t tomato-disease-detector .
```

3. **Run the Docker container**
```bash
   docker run -p 8000:8000 -p 8501:8501 tomato-disease-detector
```

4. **Access the application**
   - Frontend (Streamlit): `http://localhost:8501`
   - API Documentation (Swagger): `http://localhost:8000/docs`

#### Docker Commands Reference
```bash
# Build the image
docker build -t tomato-disease-detector .

# Run the container
docker run -p 8000:8000 -p 8501:8501 tomato-disease-detector

# Run in detached mode (background)
docker run -d -p 8000:8000 -p 8501:8501 tomato-disease-detector

# Run with custom name
docker run -d --name tomato-app -p 8000:8000 -p 8501:8501 tomato-disease-detector

# View logs
docker logs tomato-app

# Stop the container
docker stop tomato-app

# Start stopped container
docker start tomato-app

# View running containers
docker ps

# View all containers
docker ps -a

# Remove container
docker rm tomato-app

# Remove image
docker rmi tomato-disease-detector
```

## 🏗️ Architecture

### System Components

- **Frontend**: Streamlit web interface (Port 8501)
- **Backend**: FastAPI REST API (Port 8000)
- **Model**: VGG16-based CNN for image classification
- **Deployment**: Docker containerization

### Model Architecture

The model uses **VGG16** as the base with custom layers on top:

- **Base**: Pre-trained VGG16 (ImageNet weights)
- **Fine-tuning**: Last block (block5) trainable
- **Custom Layers**:
  - Flatten layer
  - Dense (256 units, ReLU)
  - Dropout (0.35)
  - Dense (128 units, ReLU)
  - Dropout (0.35)
  - Output Dense (10 units, Softmax)

### Training Details

- **Optimizer**: RMSprop (learning rate: 2e-5)
- **Loss Function**: Categorical Crossentropy
- **Training Accuracy**: 93.79%
- **Validation Accuracy**: 91.60%
- **Dataset**: 10,000 training images, 1,000 validation images
- **Image Size**: 224×224 pixels

## 🖼️ Usage

### Via Web Interface (Streamlit)

1. Navigate to `http://localhost:8501`
2. Upload a tomato leaf image using the file uploader
3. Click the "Predict" button
4. View the predicted disease and confidence score

### Via API (FastAPI)

**Using cURL:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/your/image.jpg"
```

**Using Python:**
```python
import requests

url = "http://localhost:8000/predict"
files = {"file": open("tomato_leaf.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

**Response Format:**
```json
{
  "predicted_class": "Late Blight",
  "confidence": 0.94,
  "filename": "tomato_leaf.jpg"
}
```

## 📁 Project Structure
```
Tomato_leaf/
│
├── main.py                         # FastAPI backend
├── frontend.py                     # Streamlit frontend
├── model.h5 / model.keras          # Trained model
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Docker configuration
├── .dockerignore                   # Docker ignore file
├── static/                         # Static files (if any)
└── README.md
```

## 🔧 Dependencies

Main libraries used:

- **TensorFlow/Keras**: Deep learning framework
- **FastAPI**: Modern web framework for APIs
- **Streamlit**: Frontend framework for ML apps
- **Uvicorn**: ASGI server for FastAPI
- **OpenCV**: Image processing
- **NumPy**: Numerical computations
- **Pillow**: Image handling
- **Python-multipart**: File upload handling

For a complete list, see `requirements.txt`.

## 📈 Performance

The model shows consistent performance across training and validation:

- Minimal overfitting (small gap between train/val accuracy)
- Steady loss reduction across epochs
- Good generalization to unseen data
- Fast inference time (~100ms per image)

## 🐳 Deployment

### Docker Deployment Benefits

- **Consistency**: Same environment across all platforms
- **Portability**: Easy to deploy anywhere Docker runs
- **Isolation**: No conflicts with system dependencies
- **Scalability**: Easy to scale horizontally
- **Multi-service**: FastAPI and Streamlit run together seamlessly

### Cloud Deployment Options

The Docker image can be deployed to:
- **AWS ECS/EKS**: Elastic Container Service/Kubernetes
- **Google Cloud Run**: Serverless container platform
- **Azure Container Instances**: Container hosting service
- **Heroku Container Registry**: Platform as a Service
- **DigitalOcean App Platform**: Simple container deployment
- **Railway**: Modern deployment platform

### Environment Variables

You can customize the deployment by setting environment variables:
```bash
docker run -d \
  -p 8000:8000 \
  -p 8501:8501 \
  -e MODEL_PATH=/app/model.keras \
  tomato-disease-detector
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👥 Authors

**Dhruta** - [GitHub Profile](https://github.com/Dhruta25)

## 🙏 Acknowledgments

- Dataset source: [Kaggle - Tomato Leaf Dataset](https://www.kaggle.com/datasets/kaustubhb999/tomatoleaf)
- VGG16 architecture: Visual Geometry Group, Oxford
- FastAPI framework: Sebastián Ramírez
- Streamlit framework: Streamlit Inc.
- Inspiration: Agricultural technology and precision farming initiatives

## 📧 Contact

For questions or suggestions, feel free to open an issue or reach out!

---

⭐ **Star this repository if you find it helpful!**

💡 **Try the live demo**: [Coming Soon]
