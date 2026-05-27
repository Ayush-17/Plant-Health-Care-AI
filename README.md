# Plant Health Care AI 🌱

An intelligent AI-powered system for classifying plant diseases and providing treatment recommendations using deep learning and large language models.

## Overview

This project combines computer vision with AI-powered agricultural expertise to:
- **Classify plant diseases** from images using EfficientNetV2B0
- **Provide treatment plans** with specific steps for curing diseases
- **Recommend prevention methods** to avoid crop damage
- **Suggest medicines** with precise dosages and application methods
- **Support multiple languages** for global accessibility

## Features

✨ **Key Capabilities:**
- 🔍 Accurate plant disease detection across 38+ disease categories
- 🤖 AI-powered treatment recommendations using Groq LLM
- 🌐 Multi-language support for treatment guidance
- 📊 Deep learning model trained on comprehensive plant disease dataset
- 🎯 Real-time disease classification and analysis
- 💊 Specific medicine recommendations with dosages

## Supported Plant Diseases

The model can classify diseases and conditions for:
- **Apple**: Scab, Black Rot, Cedar Apple Rust, Healthy
- **Blueberry**: Healthy
- **Cherry**: Healthy, Powdery Mildew
- **Corn (Maize)**: Cercospora Leaf Spot, Common Rust, Northern Leaf Blight, Healthy
- **Grape**: Black Rot, Esca (Black Measles), Leaf Blight, Healthy
- **Orange**: Huanglongbing (Citrus Greening)
- **Peach**: Bacterial Spot, Healthy
- **Pepper (Bell)**: Bacterial Spot, Healthy
- **Potato**: Early Blight, Late Blight, Healthy
- **Raspberry**: Healthy
- **Soybean**: Healthy
- **Squash**: Powdery Mildew
- **Strawberry**: Leaf Scorch, Healthy
- **Tomato**: 11+ disease varieties including Bacterial Spot, Early/Late Blight, Mosaic Virus, and more

## Installation

### Prerequisites
- Python 3.8+
- pip or conda package manager
- Groq API key (for AI-powered recommendations)

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ayush-17/Plant-Health-Care-AI.git
   cd Plant-Health-Care-AI
   ```

2. **Set up the Environment**
   You can run this project using Conda or standard Python virtual environments. Make sure you have Python 3.8+ and install the dependencies for both backend and frontend.

   For the Backend (FastAPI):
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

   For the Frontend (Streamlit):
   ```bash
   cd ../frontend
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Create a `.env` file in the `backend/` directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```
   - Get your API key from [Groq Console](https://console.groq.com/)

4. **Model Setup**
   - The models should be placed inside the `backend/model/` directory.
   - 📥 **[Download Models from Google Drive](https://drive.google.com/your-models-link-here)**

## Usage

### Running Locally

You can start both the FastAPI backend and Streamlit frontend using the provided PowerShell scripts:

- **Start both Backend and Frontend**:
  ```powershell
  ./start_local.ps1
  ```
- **Start Backend only**:
  ```powershell
  ./start_backend.ps1
  ```
- **Start Frontend only**:
  ```powershell
  ./start_frontend.ps1
  ```

Alternatively, you can run them manually:

1. **Start the FastAPI backend**:
   ```bash
   cd backend
   uvicorn app.main:app --port 8000 --reload
   ```
2. **Start the Streamlit frontend**:
   ```bash
   cd frontend
   streamlit run app.py
   ```

Then, open the Streamlit interface, upload a plant image, select your language, and analyze.

## Project Structure

```
Plant-Health-Care-AI/
├── backend/
│   ├── app/
│   │   ├── api/                     # API routers
│   │   ├── core/                    # Core configuration and security
│   │   ├── schemas/                 # Pydantic schemas
│   │   ├── services/                # Business logic and ML services
│   │   └── main.py                  # FastAPI application entry point
│   ├── model/
│   │   └── efficientnetv2b0_model.h5 # Trained EfficientNetV2B0 model
│   └── requirements.txt             # Backend dependencies
├── frontend/
│   ├── app.py                       # Streamlit web application
│   ├── home_page.jpeg               # UI asset
│   └── requirements.txt             # Frontend dependencies
├── start_backend.ps1                # Script to start backend
├── start_frontend.ps1               # Script to start frontend
├── start_local.ps1                  # Script to start both backend & frontend
├── .gitignore                       # Git ignore file
└── README.md                        # Project documentation
```

## Model Architecture

**EfficientNetV2B0** - A state-of-the-art neural network designed for:
- Efficient training and inference
- High accuracy on image classification tasks
- Optimized for both mobile and cloud deployment
- Transfer learning capabilities

## Technologies Used

- **TensorFlow/Keras**: Deep learning framework
- **EfficientNetV2**: Pre-trained model architecture
- **Streamlit**: Web application framework
- **Groq API**: Large language model for recommendations
- **NumPy/Pandas**: Data processing
- **Scikit-learn**: Machine learning utilities
- **Matplotlib/Seaborn**: Data visualization

## API Integration

The application uses the **Groq API** with the `llama-3.3-70b-versatile` model to provide:
- Accurate agricultural treatment plans
- Cultural and regional farming practices
- Multi-language support
- Real-time recommendations

### Treatment Information Includes:

1. **Cure**: Step-by-step treatment procedures
2. **Prevention**: Preventive measures and best practices
3. **Medicine**: Specific pharmaceutical recommendations with precise dosages

## Dependencies

```
tensorflow==2.10.0
scikit-learn==1.3.0
numpy==1.24.3
matplotlib==3.7.2
seaborn==0.13.0
pandas==2.1.0
streamlit
librosa==0.10.1
```

## Dataset

The project uses a comprehensive plant disease classification dataset containing:
- **38+ disease categories** across multiple crops
- **Balanced training, validation, and test sets**
- **High-quality annotated images** for supervised learning
- **Coverage of major agricultural crops** and common diseases

## Performance

The model achieves:
- High accuracy across all disease categories
- Fast inference time suitable for real-time applications
- Robust predictions across different image qualities and lighting conditions

## Contributing

Contributions are welcome! Areas for improvement:
- Adding more plant disease categories
- Improving model accuracy
- Adding local language support
- Enhancing the UI/UX
- Database integration for record-keeping

To contribute:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is open source and available for educational and commercial use.

## Disclaimer

⚠️ **Important**: This tool is designed to assist farmers and agricultural professionals but should not be considered a substitute for professional agricultural advice. Always verify results with plant pathologists or agricultural experts before making treatment decisions.

## Support

For issues, questions, or suggestions:
- Open an Issue on GitHub
- Check existing documentation in the notebooks
- Review the Jupyter notebooks for implementation details and examples

## Roadmap

- [ ] Mobile app version
- [ ] Real-time camera feed analysis
- [ ] Batch image processing
- [ ] Historical disease tracking
- [ ] Weather-integrated recommendations
- [ ] Expert consultation booking feature
- [ ] Offline model support

---

**Get started today and help farmers protect their crops with AI! 🌾**

Made with ❤️ for sustainable agriculture
