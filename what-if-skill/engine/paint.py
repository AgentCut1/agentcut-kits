# painterly pass on a plate (backgrounds are painted with thin ink lines, not rendered):
# mean-shift flattens CG gradients into flat paint patches; thin ink edges from Canny on the flattened image
import cv2, numpy as np
def paint(img, sp=6, sr=22, mix=0.78, ink=0.32, lo=50, hi=130):
    f = cv2.pyrMeanShiftFiltering(img, sp, sr); f = cv2.addWeighted(f, mix, img, 1 - mix, 0)
    e = cv2.Canny(cv2.GaussianBlur(f, (0, 0), 1.2), lo, hi).astype(np.float32) / 255
    e = cv2.GaussianBlur(e, (0, 0), 0.6)[..., None] * ink
    col = np.array([58, 26, 42], np.float32)   # BGR of a deep plum ink
    return np.clip(f.astype(np.float32) * (1 - e) + col * e, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    import sys; cv2.imwrite(sys.argv[2], paint(cv2.imread(sys.argv[1])))
