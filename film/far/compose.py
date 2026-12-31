"""Puts the far city into the finished street pictures and the 8-second street film.
The near street stays exactly as it was rendered; only pixels where the render shows the far city or the sky change.
Leaves are kept where the old picture is green, because their cut-out textures are not part of this folder.
  python render.py stage=old ; python render.py stage=old pass=leaf   (for each stage)
  python compose.py stills ; python compose.py film frames_in/ frames_out/"""
import sys, os, glob, numpy as np, cv2, OpenEXR
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dev
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o')
def grade(x, ev=0): return np.nan_to_num(dev.grade(np.maximum(x, 1e-6), ev))
def exr(p):
    return {k: v for q in OpenEXR.File(p).parts for k, v in q.channels.items()}
def rd(p, fog=(1.0, .62, .42), k=.0042, g=.20):                     # same haze as dev.py
    C = exr(p); X = np.nan_to_num(np.asarray(C['ViewLayer.Combined'].pixels).astype(np.float32)); Z = np.asarray(C['ViewLayer.Depth.Z'].pixels).astype(np.float32)
    a = X[..., 3:4]; f = (1-np.exp(-np.minimum(Z, 260)*k))[..., None]*np.where(Z > 4000, .25, 1)[..., None]
    return (X[..., :3]*(1-f) + np.array(fog, np.float32)*g*f*a)[..., ::-1].copy(), a[..., 0]
def layer(st):
    rgb, a = rd(f'{O}/{st}_new.exr'); la = np.asarray(exr(f'{O}/{st}_leaf.exr')['ViewLayer.Combined'].pixels).astype(np.float32)[..., 3]
    return grade(rgb, .3).astype(np.float32), a.astype(np.float32), la
def mix(o, n, a, la):
    keep = np.maximum(np.clip((o[..., 1]-np.maximum(o[..., 0], o[..., 2]) + .004)/.03, 0, 1), (o.mean(-1) < .10).astype(np.float32))*la
    A = a*(1-keep); return o*(1-A[..., None]) + n*A[..., None]
if __name__ == '__main__':
    W = '/home/claude/vachan/web/street/'
    if sys.argv[1] == 'stills':
        for st in ['old', 'empty', 'site', 'frame', 'stall', 'new', 'newdim']:
            n, a, la = layer(st); o = cv2.imread(W + st + '.webp').astype(np.float32)/255
            cv2.imwrite(f'{O}/{st}.png', (np.clip(mix(o, n, a, la), 0, 1)*255 + .5).astype(np.uint8))
    else:                                                            # film: people and cars that move stay as they were
        n, a, la = layer('old'); F = sorted(glob.glob(sys.argv[2] + '/*.png')); os.makedirs(sys.argv[3], exist_ok=True)
        med = np.median(np.stack([cv2.imread(f) for f in F[::3]]).astype(np.float32), 0)
        for i, f in enumerate(F):
            o = cv2.imread(f).astype(np.float32); mv = cv2.GaussianBlur(cv2.dilate(np.clip((np.abs(o-med).max(-1)-10)/18, 0, 1), np.ones((7, 7), np.uint8)), (0, 0), 2)
            cv2.imwrite(f'{sys.argv[3]}/{i+1:03d}.png', (np.clip(mix(o/255, n, a*(1-mv), la), 0, 1)*255 + .5).astype(np.uint8))
