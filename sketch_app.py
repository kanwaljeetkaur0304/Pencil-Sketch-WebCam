"""
Pencil Sketch Lens — real-time webcam pencil drawing effect
"""
import cv2, numpy as np, pyvirtualcam

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,  1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
cap.set(cv2.CAP_PROP_FPS, 30)
W   = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H   = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
FPS = int(cap.get(cv2.CAP_PROP_FPS)) or 30
print(f"Camera {W}x{H} @ {FPS}fps — press Q to quit")

def to_sketch(frame, orig=None):
    if orig is None: orig = frame
    grey    = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Invert and blur for dodge blend
    inv     = cv2.bitwise_not(grey)
    blur    = cv2.GaussianBlur(inv, (21, 21), 0)
    # Dodge blend
    sketch  = cv2.divide(grey, cv2.bitwise_not(blur), scale=256.0)
    # Invert so strokes are dark on white
    sketch  = cv2.bitwise_not(sketch)
    # Boost contrast — pull dark strokes much darker
    sketch  = np.clip(sketch.astype(np.float32) * 2.5, 0, 255).astype(np.uint8)
    sketch  = cv2.bitwise_not(sketch)
    return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)

def run(send_fn=None):
    while True:
        ret, frame = cap.read()
        if not ret: break
        out = to_sketch(frame, orig=frame)
        if send_fn: send_fn(out)
        cv2.imshow("Pencil Sketch  [Q to quit]", out)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

try:
    with pyvirtualcam.Camera(width=W, height=H, fps=FPS,
                              fmt=pyvirtualcam.PixelFormat.BGR,
                              device='OBS Virtual Camera') as vcam:
        print(f"Virtual camera: {vcam.device}")
        run(lambda f: (vcam.send(f), vcam.sleep_until_next_frame()))
except Exception as e:
    print(f"Preview only ({e})")
    run()

cap.release()
cv2.destroyAllWindows()
