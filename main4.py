import cv2  # OpenCV library for image processing
import numpy as np  # NumPy library for array operations

# Function to capture image from webcam
def capture_image():
  cap = cv2.VideoCapture(0)  # 0 for default webcam
  ret, frame = cap.read()
  cap.release()
  return frame

# Function to analyze skintone (simplified version)
def analyze_skintone(image):
  # Convert image to HSV color space
  hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
  # Define ranges for skin tone in HSV (replace with a trained model for better accuracy)
  lower_skin = np.array([0, 20, 70], dtype=np.uint8)
  upper_skin = np.array([20, 255, 255], dtype=np.uint8)
  # Create a mask for skin pixels
  skin_mask = cv2.inRange(hsv_image, lower_skin, upper_skin)
  # Extract average color from skin area
  average_color = cv2.mean(image, mask=skin_mask)
  # Convert average color to BGR for easier processing
  bgr_color = (average_color[0], average_color[1], average_color[2])
  return bgr_color

# Function to recommend foundation (replace with logic based on color analysis)
def recommend_foundation(skintone):
  # Placeholder logic, replace with a foundation shade recommendation system based on skintone
  if skintone[0] > skintone[1] and skintone[0] > skintone[2]:
    return "Cool-toned foundation"
  elif skintone[1] > skintone[0] and skintone[1] > skintone[2]:
    return "Warm-toned foundation"
  else:
    return "Neutral-toned foundation"

# Main program flow
image = capture_image()
skintone = analyze_skintone(image)
recommendation = recommend_foundation(skintone)

print("Your skintone is approximately:", skintone)
print("We recommend a", recommendation)

# Display captured image
cv2.imshow("Captured Image", image)
cv2.waitKey(0)  # Wait for a key press to close the window
cv2.destroyAllWindows()
