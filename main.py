import cv2
import numpy as np
from sklearn.cluster import KMeans
from collections import defaultdict
import pandas as pd
data = pd.read_csv("Training and Testing Datasets for skin colour charecterisation.csv")

# Foundation shade data (replace with actual data from makeup brands)
foundation_data = {
    "Light": [
        (230, 220, 210),  # Light 1
        (220, 210, 200),  # Light 2
        (210, 200, 190)   # Light 3
    ],
    "Medium": [
        (200, 190, 180),  # Medium 1
        (190, 180, 170),  # Medium 2
        (180, 170, 160)   # Medium 3
    ],
    "Dark": [
        (170, 160, 150),  # Dark 1
        (160, 150, 140),  # Dark 2
        (150, 140, 130)   # Dark 3
    ]
}

# Function to capture a frame from the webcam
def capture_frame():
    cap = cv2.VideoCapture(0)  # Assuming webcam at index 0
    ret, frame = cap.read()
    cap.release()
    return frame

# Function to detect the face (replace with a robust face detection algorithm)
def detect_face(frame):
    # Simulate face detection using a rough ROI (replace with actual detection)
    face_roi = frame[100:300, 100:300]  # Assuming a central face location
    return face_roi

# Function to analyze skin tone (simplified approach)
def analyze_skin_tone(face_roi):
    # Convert to HSV color space
    hsv_image = cv2.cvtColor(face_roi, cv2.COLOR_BGR2HSV)

    # Extract pixel values from the face region
    pixel_values = hsv_image.reshape((-1, 3))

    # K-Means clustering for basic skin tone categorization
    kmeans = KMeans(n_clusters=3, random_state=0)
    kmeans.fit(pixel_values)

    # Determine dominant cluster (assuming cluster centers represent skin tones)
    dominant_cluster = np.argmax(np.bincount(kmeans.labels_))
    skin_tone_labels = ["Light", "Medium", "Dark"][dominant_cluster]

    return skin_tone_labels

# Function to recommend foundation shades based on skin tone (simplified)
def recommend_foundation(skin_tone):
    # Calculate average color values for each foundation shade category
    foundation_array = np.array([value for value in foundation_data.values()])
    distances  = {category: np.linalg.norm(face_color - foundation_array[category]) for category in foundation_data
    }

    # Calculate Euclidean distances between the face region's average color and foundation averages
    face_color = cv2.mean(detect_face(capture_frame()))  # Assuming face detection is done in main loop
    distances = {category: np.linalg.norm(face_color.reshape(1. -1) - foundation_averages[category]) for category in foundation_data} # type: ignore

    # Recommend the foundation shade with the closest distance
    closest_shade_category = min(distances, key=distances.get)
    closest_shade = foundation_data[closest_shade_category][np.argmin(distances[closest_shade_category])]

    return closest_shade_category, closest_shade

def main():
    while True:
        frame = capture_frame()
        face_roi = detect_face(frame)
        skin_tone = analyze_skin_tone(face_roi)

        recommended_category, recommended_shade = recommend_foundation(skin_tone)

        # Display results (replace with a more visually appealing interface)
        print(f"Skin Tone: {skin_tone}")
        print(f"Recommended Foundation Shade: {recommended_category} - {recommended_shade}")
        cv2.imshow("Skin Tone Analyzer", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
