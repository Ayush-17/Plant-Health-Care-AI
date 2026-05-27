import tensorflow as tf
from app.core.logging import logger
from app.core.config import settings

class ModelLoader:
    def __init__(self):
        self.model = None

    def load_model(self):
        try:
            logger.info(f"Loading model from {settings.MODEL_PATH}")
            self.model = tf.keras.models.load_model(settings.MODEL_PATH, compile=False)
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.error(f"Could not load the TensorFlow model: {e}")
            self.model = None
            
    def get_model(self):
        return self.model

model_loader = ModelLoader()
