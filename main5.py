import cv2
import numpy as np
from colormath.color_objects import*
from sklearn.neighbors import KNeighborsClassifier

from main4 import analyze_skintone  # Assuming kNN approach

# Function to capture image from webcam
def capture_image():
  cap = cv2.VideoCapture(0)  # 0 for default webcam
  ret, frame = cap.read()
  cap.release()
  return frame

def analyze_skintone(image):
  if image is None:
        print("Failed to capture image!")
        # Handle the error or exit gracefully (e.g., return None)
        return None  # Or handle differently based on your needs
  
  # Convert image to HSV color space
  hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
  # Define ranges for skin tone in HSV (replace with a trained model for better accuracy)
  lower_skin = np.array([0, 20, 70], dtype=np.uint8)
  upper_skin = np.array([20, 255, 255], dtype=np.uint8)
  # Create a mask for skin pixels
  skin_mask = cv2.inRange(hsv_image, lower_skin, upper_skin)
  # Calculate average color of pixels within the skin mask
  average_color = cv2.mean(image, mask=skin_mask)
  # Print the type of bgr_color for debugging
  print(type(bgr_color)) 
   # Assuming average_color is a NumPy array (may vary depending on OpenCV version)
  if len(average_color.shape) == 1:
        bgr_color = tuple(average_color)  # Convert to tuple (BGR values)
  else:
        bgr_color = tuple(average_color[0])  # Assuming first element holds BGR

    # Convert BGR color to Lab for analysis
        lab_color = cv2.COLOR_LAB2BGR(*bgr_color)

  return lab_color


# Function to extract features (optional, for kNN)
def extract_features(image):
   # Extract relevant features from image and lab_color
    features = [lab_color.lab_l, lab_color.lab_a, lab_color.lab_b]
    return features

# kNN model loading/training (replace with your logic)
def load_knn_model(dataset_path):
    # Load pre-trained kNN model from dataset
    # OR
    # Train a kNN model using your dataset (replace with training logic)
    knn_model = KNeighborsClassifier()
    # ... (training code)
    return knn_model

# Foundation recommendation based on kNN
def recommend_foundation(knn_model, lab_color):
    # Extract features if using kNN
    features = extract_features(image)  # Modify if not using features

    # Predict foundation shade
    predicted_shade = knn_model.predict([features])[0]  # Replace with features if used

    # Recommend foundation based on prediction (replace with your mapping)
    foundation_recommendation = {
        "shade1": "Cool-toned foundation",
        "shade2": "Warm-toned foundation",
        # ... add more shades and recommendations ...
    }[predicted_shade]
    return foundation_recommendation

# Main program flow
image = capture_image()
lab_color = analyze_skintone(image)

# Load kNN model (replace with actual model loading or training logic)
knn_model = load_knn_model(r"CCSG training dataset.csv")
knn_model = load_knn_model(r"FSCD training dataset.csv")
knn_model = load_knn_model(r"SSCC training dataset.csv")
knn_model = load_knn_model(r"testing dataset.csv")

recommendation = recommend_foundation(knn_model, lab_color)

print("Your skintone is approximately:", lab_color)
print("We recommend a", recommendation)

# Display captured image
cv2.imshow("Captured Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
