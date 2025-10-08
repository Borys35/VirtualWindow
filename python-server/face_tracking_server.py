from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import cv2
import mediapipe as mp
import threading

json_to_send = {
    'nose': {
        'x': 0,
        'y': 0,
        'z': 0,
    }
}

class HeadTransformHTTP(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()

        self.wfile.write(json.dumps(json_to_send).encode('utf-8'))

def start_server():
    server = HTTPServer(("", 8000), HeadTransformHTTP)
    print("Server now running...")
    server.serve_forever()

threading.Thread(target=start_server, daemon=True).start()

cap = cv2.VideoCapture(0)
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            # Nose tip landmark (1) can be used for movement tracking
            nose = face_landmarks.landmark[1]
            print("Nose position:", nose.x, nose.y, nose.z)
            json_to_send = {
                'nose': {
                    'x': nose.x,
                    'y': nose.y,
                    'z': nose.z,
                }
            }

    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()