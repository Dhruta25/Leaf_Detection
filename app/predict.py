from tensorflow.keras.models import load_model
import numpy as np

from app.utils import preprocess_image
from app.config import CLASS_NAMES

model = load_model("model.h5")

def predict_disease(image):
    processed_img = preprocess_image(image)
    prediction = model.predict(processed_img)
    class_index = np.argmax(prediction[0])
    confidence = float(np.max(prediction[0]))
    prediction_class = CLASS_NAMES[class_index]
    return prediction_class , round(confidence ,2)