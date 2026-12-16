"""Post step for Qwen frames: neutral white balance so lit faces land on clean white,
then measurements (colour strength = mean HSV saturation %, red/blue ratio, face R-B)."""
import sys, numpy as np, cv2
TARGET = np.array([242, 247, 250], np.float32)  # BGR of (250,247,242)

def whites(img):
    g = img.astype(np.float32); lum = g.mean(2)
    h, w = lum.shape; c = lum[h//10:h*9//10, w//10:w*9//10]
    thr = np.percentile(c, 95)
    return np.median(g[lum >= thr], axis=0)

def balance(img, sat=1.0):
    wp = whites(img); gain = TARGET / wp
    gain = np.clip(gain, 0.9, 1.5)
    out = np.clip(img.astype(np.float32) * gain, 0, 255)
    if sat != 1.0:
        hsv = cv2.cvtColor(out.astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * sat, 0, 255)
        out = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return out.astype(np.uint8), gain

def measure(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    wp = whites(img)
    return dict(sat=round(float(hsv[..., 1].mean()) / 2.55, 1),
                rb=round(float(img[..., 2].mean() / max(img[..., 0].mean(), 1)), 2),
                face_r_minus_b=round(float(wp[2] - wp[0]), 1),
                white=[int(x) for x in wp[::-1]])

if __name__ == '__main__':
    for f in sys.argv[1:]:
        im = cv2.imread(f); m0 = measure(im)
        out, gain = balance(im); m1 = measure(out)
        if m1['sat'] > 43:
            out, gain = balance(im, sat=43 / m1['sat']); m1 = measure(out)
        o = f.rsplit('.', 1)[0] + '_wb.png'; cv2.imwrite(o, out)
        print(f, '\n  before', m0, '\n  after ', m1, 'gain BGR', np.round(gain, 2))
