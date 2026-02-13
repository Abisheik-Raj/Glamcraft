from flask import Flask, render_template, request, jsonify
import cv2
import dlib
import numpy as np
import joblib
from imutils import face_utils
from rules import RULES
from deepface import DeepFace

app = Flask(__name__)

# --- Load models ---
model = joblib.load("tools/face_shape_xgb.pkl")
scaler = joblib.load("tools/scaler_xgb.pkl")
le = joblib.load("tools/label_encoder_xgb.pkl")
predictor_path = "tools/shape_predictor_68_face_landmarks.dat"
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(predictor_path)

# --- Helper functions ---
def detect_detailed_eye_shape(eye):
    left_corner, top_left, top_right, right_corner, bottom_right, bottom_left = eye
    width = np.linalg.norm(left_corner - right_corner)
    height = np.linalg.norm((top_left + top_right)/2 - (bottom_left + bottom_right)/2)
    ratio = height / width
    slope = (right_corner[1] - left_corner[1]) / (right_corner[0] - left_corner[0] + 1e-5)
    top_avg = (top_left[1] + top_right[1]) / 2
    bottom_avg = (bottom_left[1] + bottom_right[1]) / 2
    coverage = (bottom_avg - top_avg) / width
    if ratio > 0.45:
        return "Round"
    elif ratio < 0.25 and coverage < 0.2:
        return "Monolid"
    elif coverage < 0.25:
        return "Hooded"
    elif slope > 0.1:
        return "Upturned"
    elif slope < -0.1:
        return "Downturned"
    else:
        return "Almond"

def detect_lip_shape(mouth_landmarks):
    left = mouth_landmarks[0]
    right = mouth_landmarks[6]
    top = (mouth_landmarks[2] + mouth_landmarks[3]) / 2
    bottom = (mouth_landmarks[9] + mouth_landmarks[10]) / 2
    width = np.linalg.norm(right - left)
    height = np.linalg.norm(bottom - top)
    ratio = width / (height + 1e-5)
    return "Wide" if ratio > 2.0 else "Thin"

def analyze_frame(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    rects = detector(gray, 1)
    if len(rects) == 0:
        return {"error": "No face detected"}

    rect = rects[0]
    shape = predictor(gray, rect)
    shape = face_utils.shape_to_np(shape)

    # --- Gender Detection ---
    try:
        gender_result = DeepFace.analyze(frame, actions=['gender'], enforce_detection=False)
        gender = gender_result[0]['dominant_gender']
    except Exception:
        gender = "Unknown"

    # Face shape prediction
    jawline = shape[0:17]
    left_eyebrow = shape[17:22]
    right_eyebrow = shape[22:27]
    left_eye = shape[36:42]
    right_eye = shape[42:48]
    features = np.vstack((jawline, left_eyebrow, right_eyebrow, left_eye, right_eye))
    flat_features = np.hstack((features[:, 0], features[:, 1])).reshape(1, -1)
    flat_features_scaled = scaler.transform(flat_features)
    pred_label = le.inverse_transform(model.predict(flat_features_scaled))[0]

    left_eye_shape = detect_detailed_eye_shape(shape[36:42])
    right_eye_shape = detect_detailed_eye_shape(shape[42:48])
    lip_shape = detect_lip_shape(shape[48:68])

    result = {
        "gender": gender,
        "face_shape": pred_label,
        "left_eye": left_eye_shape,
        "right_eye": right_eye_shape,
        "lip_shape": lip_shape
    }

    result["recommendations"] = RULES
    return result

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/capture', methods=['POST'])
def capture():
    if 'image' not in request.files:
        return jsonify({"error": "No image received"})

    file = request.files['image']
    file_bytes = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    frame = cv2.flip(frame, 1)

    result = analyze_frame(frame)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
