#!/usr/bin/env python3
"""Vídeos en los que sale Juankar: de su grabación a avatar.mp4 y voz.wav, para seguir con el mismo montaje que los de NEOX.
Se usa desde la carpeta de trabajo que crea nuevo_video.sh. El orden está en la skill juankar-produccion.

  juankar.py prepara <grabación> ["0.4-5.2,5.6-12.1"]  deja grabacion.mp4, voz.wav y video.json. Los tramos son lo que se conserva
  juankar.py palabras [guion.txt]                      tiempo de cada palabra y pausas (palabras.json)
  juankar.py recorte                                   saca a Juankar de su fondo (fig.mkv y alfa.mkv)
  juankar.py hondura                                   mide qué está cerca y qué lejos en fondo.png (cerca.npy)
  juankar.py fotos <plano> <segundo> [segundo ...]     fotos de prueba de un plano de plan.json
  juankar.py planos [01 02 ...]                        monta los planos (S_01.mp4 ...)
  juankar.py une                                       los junta con su voz: avatar.mp4
  juankar.py verifica [vídeo]                          labios: tiene que dar desfase 0 en todos los planos

Todo se hace en este ordenador: su cara y su voz no se mandan a ningún sitio."""
import sys, os, json, math, re, unicodedata, difflib, subprocess as sp
import numpy as np

W, H = 1080, 1920
MOD = os.environ.get('JUANKAR_MODELOS', os.path.expanduser('~/.cache/juankar_modelos')).rstrip('/') + '/'
FF = ['ffmpeg', '-y', '-loglevel', 'error']


def carga(f): return json.load(open(f, encoding='utf8'))


def fotogramas(f, ini, n, fps, pf='rgb24', ch=3, vf=None):
    """n fotogramas de f a partir del número ini, uno a uno"""
    p = sp.Popen(['ffmpeg', '-loglevel', 'error', '-ss', f'{max(ini / fps - .002, 0):.4f}', '-i', f] + (['-vf', vf] if vf else [])
                 + ['-frames:v', str(n), '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', pf, '-'], stdout=sp.PIPE)
    while True:
        q = p.stdout.read(W * H * ch)
        if len(q) < W * H * ch: return
        yield np.frombuffer(q, np.uint8).reshape((H, W) + ((ch,) if ch > 1 else ()))


def escribe(f, fps, pf, codec): return sp.Popen(FF + ['-f', 'rawvideo', '-pix_fmt', pf, '-s', f'{W}x{H}', '-r', str(fps), '-i', '-'] + codec + [f], stdin=sp.PIPE)


def cierra(p):
    p.stdin.close()
    if p.wait(): sys.exit('ffmpeg ha fallado al escribir')


def cuantos(f): return int(sp.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', f]).split(b',')[0])


# ---------------------------------------------------------------- 1. la grabación
def prepara(f, tramos=''):
    v = [s for s in json.loads(sp.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', f]))['streams'] if s['codec_type'] == 'video'][0]
    a, b = map(int, v['avg_frame_rate'].split('/')); r = a / b
    fps = min((24, 25, 30), key=lambda k: min(abs(r - k), abs(r - 2 * k)))                 # sin repetir ni saltar fotogramas
    hdr = v.get('color_transfer') in ('arib-std-b67', 'smpte2084')                         # HDR del iPhone: se pasa a color normal
    tono = 'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,' if hdr else ''
    dur = float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
    T = [tuple(map(float, t.split('-'))) for t in tramos.split(',')] if tramos else [(0, dur)]
    T = [(round(x * fps), min(round(y * fps), int(dur * fps))) for x, y in T]; n = len(T)  # se corta justo entre dos fotogramas: imagen y voz a la vez
    fc = (f'[0:v]fps={fps}:start_time=0,{tono}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,format=yuv420p,split={n}'
          + ''.join(f'[v{i}]' for i in range(n)) + f';[0:a]aresample=48000:async=1:first_pts=0,aformat=channel_layouts=mono,asplit={n}' + ''.join(f'[a{i}]' for i in range(n)) + ';')
    for i, (x, y) in enumerate(T):
        d = (y - x) / fps
        fc += (f'[v{i}]trim=start={x / fps - .002:.4f}:end={y / fps - .002:.4f},setpts=PTS-STARTPTS[V{i}];'
               f'[a{i}]atrim=start={x / fps:.4f}:end={y / fps:.4f},asetpts=PTS-STARTPTS,apad=whole_dur={d:.4f},afade=t=in:d=0.01,afade=t=out:st={d - .01:.4f}:d=0.01[A{i}];')
    fc += ''.join(f'[V{i}][A{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    sp.run(FF + ['-i', f, '-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '8', 'grabacion.mp4', '-map', '[a]', '-c:a', 'pcm_s16le', 'voz.wav'], check=True)
    N = cuantos('grabacion.mp4'); json.dump({'fps': fps, 'n': N, 'dur': N / fps}, open('video.json', 'w'))
    print(f'{N / fps:.2f} s a {fps} fotogramas por segundo' + (', pasado de HDR a color normal' if hdr else '') + ('' if 27 <= N / fps <= 33 else '. OJO: lo normal es entre 28 y 32 s'))


def palabras(guion=None):
    import sherpa_onnx
    M = MOD + 'sherpa-onnx-nemo-fast-conformer-ctc-es-1424/'
    x = np.frombuffer(sp.check_output(['ffmpeg', '-loglevel', 'error', '-i', 'voz.wav', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), np.float32)
    e = 20 * np.log10(np.sqrt(np.convolve(x ** 2, np.ones(320) / 320, 'same')[::160]) + 1e-6); on = e > np.percentile(e, 95) - 21
    pau = []; i = 0
    while i < len(on):
        j = i
        while j < len(on) and not on[j]: j += 1
        if j - i >= 12: pau.append((i / 100, j / 100))
        i = j + 1
    fin = len(x) / 16000; c = [0.]                                                          # se escucha a trozos de 12 s como mucho, cortando en las pausas
    med = [(p + q) / 2 for p, q in pau if p > .3 and q < fin - .3]
    while fin - c[-1] > 12:
        k = [m for m in med if c[-1] + 2 < m <= c[-1] + 12]; c.append(k[-1] if k else c[-1] + 12)
    r = sherpa_onnx.OfflineRecognizer.from_nemo_ctc(model=M + 'model.onnx', tokens=M + 'tokens.txt', num_threads=4); w = []
    for p, q in zip(c, c[1:] + [fin]):
        s = r.create_stream(); s.accept_waveform(16000, x[int(p * 16000):int(q * 16000)]); r.decode_stream(s); nuevo = True
        for t, ts in zip(s.result.tokens, s.result.timestamps):
            if nuevo or t[:1] in '▁ ': w.append([t.strip('▁ '), p + ts])
            else: w[-1][0] += t
            nuevo = False
    w = [z for z in w if z[0]]; duda = []
    if guion:                                                                               # lo escrito manda en las letras y lo oído en los tiempos
        limpia = lambda t: re.sub(r'\W', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
        G = [t for t in open(guion, encoding='utf8').read().split() if limpia(t)]; R = [[t, None] for t in G]
        for tag, a, b, p, q in difflib.SequenceMatcher(None, [limpia(t) for t in G], [limpia(z[0]) for z in w], autojunk=False).get_opcodes():
            if tag == 'equal' or (tag == 'replace' and b - a == q - p):
                for k in range(b - a): R[a + k][1] = w[p + k][1]
            if tag != 'equal': duda.append(f'hacia {w[min(p, len(w) - 1)][1]:.1f} s el guion dice "{" ".join(G[a:b])}" y se oye "{" ".join(z[0] for z in w[p:q])}"')
        sab = [k for k, z in enumerate(R) if z[1] is not None]                              # las que no se han reconocido se reparten entre sus vecinas
        for k, v in enumerate(np.interp(range(len(R)), sab, [R[k][1] for k in sab])): R[k][1] = float(v)
        w = R
    fija = {}; tope = {}                                                                    # tras una pausa, la palabra empieza donde vuelve la voz
    for p, q in pau:
        k = [i for i in range(len(w) - 1) if w[i][1] <= p + .2 and p - .05 <= w[i + 1][1] <= q + .3]
        if k: i = min(k, key=lambda i: (w[i][0][-1] not in '.,:;?!…', abs(w[i][1] - p + .3))); fija[i + 1] = q; tope[i] = p - .06
    for i, z in enumerate(w):                                                               # el modelo marca una décima tarde
        z[1] = max(fija.get(i, min(z[1] - .1, tope.get(i, 1e9))), w[i - 1][1] + .06 if i else 0)
    w = [[t, a, min([w[i + 1][1] if i + 1 < len(w) else fin] + [p for p, q in pau if p > a + .05])] for i, (t, a) in enumerate(w)]
    json.dump({'words': [{'text': t, 'start': round(a, 2), 'end': round(b, 2)} for t, a, b in w], 'pausas': [[round(a, 2), round(b, 2)] for a, b in pau]}, open('palabras.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print(' '.join(f'{t}[{a:.2f}]' for t, a, b in w)); print('pausas', ' '.join(f'{a:.2f}-{b:.2f}' for a, b in pau)); print(len(w), 'palabras')
    for d in duda: print('REVISA:', d)


# ---------------------------------------------------------------- 2. sacarlo de su fondo
def _tramo(a, b, k):
    import onnxruntime as ort
    a, b = int(a), int(b); fps = carga('video.json')['fps']; w = min(a, 12); o = ort.SessionOptions(); o.intra_op_num_threads = 1   # 12 fotogramas de calentamiento
    s = ort.InferenceSession(MOD + 'rvm_r50.onnx', o, providers=['CPUExecutionProvider'])
    al = escribe(f'alfa_{k}.mkv', fps, 'gray', ['-c:v', 'ffv1']); fg = escribe(f'fig_{k}.mkv', fps, 'rgb24', ['-c:v', 'libx264rgb', '-preset', 'ultrafast', '-crf', '6'])
    r = [np.zeros((1, 1, 1, 1), np.float32)] * 4; dr = np.array([.3], np.float32)
    for n, q in enumerate(fotogramas('grabacion.mp4', a - w, b - a + w, fps)):
        f, m, *r = s.run(None, {'src': (q.astype(np.float32) / 255).transpose(2, 0, 1)[None], 'r1i': r[0], 'r2i': r[1], 'r3i': r[2], 'r4i': r[3], 'downsample_ratio': dr})
        if n >= w: al.stdin.write((m[0, 0] * 255 + .5).astype(np.uint8).tobytes()); fg.stdin.write((f[0].transpose(1, 2, 0).clip(0, 1) * 255 + .5).astype(np.uint8).tobytes())
    cierra(al); cierra(fg)


def recorte():
    N = carga('video.json')['n']; p = min(4, os.cpu_count() or 1, max(1, N // 40)); c = [round(N * j / p) for j in range(p + 1)]
    P = [sp.Popen([sys.executable, __file__, '_tramo', str(c[j]), str(c[j + 1]), str(j)]) for j in range(p)]
    if any([q.wait() for q in P]): sys.exit('ha fallado el recorte')
    for z in ('alfa', 'fig'):
        open(z + '.txt', 'w').write(''.join(f"file '{z}_{j}.mkv'\n" for j in range(p))); sp.run(FF + ['-f', 'concat', '-i', z + '.txt', '-c', 'copy', z + '.mkv'], check=True)
    print('recortado:', cuantos('alfa.mkv'), 'de', N, 'fotogramas')


# ---------------------------------------------------------------- 3. el sitio donde está
def hondura():
    import onnxruntime as ort, cv2
    s = ort.InferenceSession(MOD + 'da2s.onnx', providers=['CPUExecutionProvider']); ent = s.get_inputs()[0].name
    im = cv2.cvtColor(cv2.imread('fondo.png'), cv2.COLOR_BGR2RGB); h, w = im.shape[:2]

    def dep(x):
        y = (cv2.resize(x, (518, 518), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 - np.array([.485, .456, .406], np.float32)) / np.array([.229, .224, .225], np.float32)
        return cv2.resize(s.run(None, {ent: y.transpose(2, 0, 1)[None]})[0][0], (x.shape[1], x.shape[0]), interpolation=cv2.INTER_CUBIC)
    G = dep(im); G = (G - G.min()) / (G.max() - G.min()); A = np.zeros((h, w), np.float32); C = A.copy()
    r = np.clip(np.minimum(np.arange(h), np.arange(h)[::-1]) / (h * .22), .02, 1)[None]      # trozos cuadrados que se solapan, casados con la visión de conjunto
    for x in np.unique(np.linspace(0, max(w - h, 0), max(1, math.ceil(w / h * 2))).astype(int)):
        t = im[:, x:x + h]; d = dep(t); g = G[:, x:x + h]; q = np.linalg.lstsq(np.stack([d.ravel()[::97], np.ones(d.size)[::97]], 1), g.ravel()[::97], rcond=None)[0]
        A[:, x:x + h] += (d * q[0] + q[1]) * r[:, :t.shape[1]]; C[:, x:x + h] += r[:, :t.shape[1]]
    D = A / np.maximum(C, 1e-6); I = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255; b = lambda z: cv2.blur(z, (21, 21))
    mi, mp = b(I), b(D); a = (b(I * D) - mi * mp) / (b(I * I) - mi * mi + 1e-3); D = b(a) * I + b(mp - a * mi); lo, hi = np.percentile(D, 3), np.percentile(D, 99)
    np.save('cerca.npy', np.clip((D - lo) / (hi - lo), 0, 1).astype(np.float32)); print('cerca.npy', w, 'x', h)


_F = {}


def fondo(d, v):
    """la foto del sitio con un movimiento de cámara lento: lo cercano se desplaza más que lo lejano"""
    import cv2
    if not _F:
        im = cv2.cvtColor(cv2.imread('fondo.png'), cv2.COLOR_BGR2RGB); D = np.load('cerca.npy'); h = im.shape[0]
        C = cv2.GaussianBlur(cv2.dilate(np.median(D[int(.28 * h):int(.60 * h)], axis=0)[None].astype(np.float32), np.ones((1, 7))), (0, 0), 4)[0]
        X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
        _F.update(im=im, D=cv2.GaussianBlur(cv2.dilate(D, np.ones((5, 5))), (0, 0), 3), R=np.repeat(C[None], h, 0).astype(np.float32), X=X, Y=Y)
    im = _F['im']; h, w = im.shape[:2]; k = w / 2000; z = d.get('z', 1.12) + (d.get('z1', d.get('z', 1.12) + .04) - d.get('z', 1.12)) * v; a = h / z; e = a / H
    y0 = min(h - a - 1, max(0, d.get('hy', .53) * h - .455 * a)); sx = d.get('cx', 1000) * k - a * W / H / 2 + _F['X'] * e; sy = y0 + _F['Y'] * e
    q = cv2.remap(_F['R'] if d.get('recto') else _F['D'], sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)   # recto: las columnas no se ondulan
    return cv2.remap(im, sx + d.get('mx', 24) * k * .62 * (v - .5) * 2 * (.22 + q), sy, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


# ---------------------------------------------------------------- 4. los planos
LLENA = f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1'


def mezcla_xy(d, v):
    e = v * v * (3 - 2 * v); y0 = d.get('y0', 700); s0 = d.get('s0', 1.1); x0 = d.get('x0', 0)
    return s0 + (d.get('s1', s0 + .04) - s0) * e, W / 2 + x0 + (d.get('x1', x0) - x0) * e, y0 + (d.get('y1', y0) - y0) * e


def coloca(P, d, v):
    """escala y sitio de la figura: la cara (P['cara']) cae en (540+x, y). Si le falta cuerpo por abajo, se baja"""
    cx, cy = P['cara'][:2]; s, X, Y = mezcla_xy(d, v); return s, X, max(Y, H - s * (H - cy) + 1), cx, cy


def plano(n, fotos=None):
    import cv2
    cv2.setNumThreads(1); P = carga('plan.json'); d = [p for p in P['planos'] if p['n'] == n][0]; d = {**P.get('comun', {}), **d}; fps = carga('video.json')['fps']; a, b = d['a'], d['b']; N = b - a
    if d.get('apoyo'):                                                                      # plano de apoyo: otra imagen mientras se le oye
        if not fotos: sp.run(FF + ['-ss', str(d.get('desde', 0)), '-i', d['apoyo'], '-vf', f'fps={fps},{LLENA}', '-frames:v', str(N), '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', f'S_{n}.mp4'], check=True)
        return
    A = fotogramas('alfa.mkv', a, N, fps, 'gray', 1); F = fotogramas('fig.mkv', a, N, fps); rng = np.random.default_rng(7)
    clip = fotogramas(d['clip'], round(d.get('desde', 0) * fps), N, fps, vf=f'fps={fps},{LLENA}') if d.get('clip') else None
    x = np.arange(256) / 255.; L = np.stack([np.clip(g * x / (1 + (g - 1) * x * x), 0, 1) * 255 for g in d.get('gana', [1, 1, 1])], 1).astype(np.float32)   # luz: el blanco se queda en blanco
    grano = [rng.normal(0, 2.2, (H, W, 1)).astype(np.float32) for _ in range(6)]; gy = d.get('gy', 1400); t = np.linspace(0, 1, H - gy); som = np.ones((H, 1, 1), np.float32); som[gy:, 0, 0] = 1 - d.get('bajo', .4) * (t * t * (3 - 2 * t))
    quiero = {round(z * fps) - a for z in fotos} if fotos else None; sale = None if fotos else escribe(f'S_{n}.mp4', fps, 'rgb24', ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', '-threads', '1']); ub = None; aviso = set()
    for i in range(N):
        f, al = next(F), next(A)
        if clip: ub = next(clip, ub)
        if quiero is not None and i not in quiero: continue
        v = i / max(N - 1, 1); s, X, Y, cx, cy = coloca(P, d, v); K = np.array([[s, 0, X - s * cx], [0, s, Y - s * cy]], np.float32)
        if Y > mezcla_xy(d, v)[2] + 1: aviso.add('le falta cuerpo por abajo y se ha bajado: acércalo (s0) o baja la cara (y0)')
        if (K[0, 2] > 2 and al[:, :3].max() > 60) or (K[0, 2] + s * W < W - 2 and al[:, -3:].max() > 60): aviso.add('se ve el corte de su hombro o su brazo: céntralo más (x0) o acércalo (s0)')
        g = np.stack([L[f[..., c], c] for c in range(3)], -1); fi = cv2.warpAffine(g, K, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        q = np.clip((cv2.warpAffine(al.astype(np.float32), K, (W, H), flags=cv2.INTER_LINEAR) / 255 - .06) / .90, 0, 1)
        if q[-30:, int(max(X - 200, 0)):int(X + 200)].mean() < .5: aviso.add('el cuerpo se acaba antes del borde de abajo: acércalo (s0). Si la grabación se funde a negro, hay que reconstruir la ropa como en fuente/juankar_oficina/compone.py')
        if s > 1: fi = (fi + min((s - 1) * .9, .55) * (fi - cv2.GaussianBlur(fi, (0, 0), 2.))).clip(0, 255)
        bg = cv2.GaussianBlur((ub if clip else fondo(d, .5 * v + .5 * v * v * (3 - 2 * v))).astype(np.float32), (0, 0), d.get('blur', 4.2))
        if d.get('sol'):                                                                    # luz cálida del lado de la ventana (-1 izquierda, 1 derecha), sin tocar los rasgos
            la = np.clip(((np.arange(W) - X) / (300 * s) * d['sol'] - .15) / .85, 0, 1); la = la * la * (3 - 2 * la); fi = fi * (1 + la[None, :, None] * np.array([.17, .105, .03], np.float32) * d.get('fs', 1.))
        lz = cv2.resize(cv2.GaussianBlur(cv2.resize(bg, (135, 240), interpolation=cv2.INTER_AREA), (0, 0), 5), (W, H)); bor = cv2.resize(cv2.GaussianBlur(cv2.resize(1 - q, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 4), (W, H))
        fi = 255 - (255 - fi) * (255 - lz * (bor * d.get('luz', .42))[..., None]) / 255       # el borde coge la luz del sitio
        o = ((fi * q[..., None] + bg * (1 - q[..., None])) * som + grano[i % 6]).clip(0, 255).astype(np.uint8)
        if fotos: cv2.imwrite(f'foto_{n}_{(a + i) / fps:.2f}.jpg', o[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 93])
        else: sale.stdin.write(o.tobytes())
    if sale: cierra(sale)
    print('plano', n, 'hecho', *(['·', *aviso] if aviso else []), flush=True)


def planos(*cuales):
    P = carga('plan.json')['planos']; N = carga('video.json')['n']; e = 0
    for d in P:
        if d['a'] != e: sys.exit(f"el plano {d['n']} empieza en {d['a']} y tendría que empezar en {e}")
        e = d['b']
    if e != N: sys.exit(f'los planos acaban en {e} y la grabación tiene {N} fotogramas')
    cola = [d['n'] for d in P if not cuales or d['n'] in cuales]; vivos = []; mal = 0
    while cola or vivos:
        while cola and len(vivos) < min(4, os.cpu_count() or 1): vivos.append(sp.Popen([sys.executable, __file__, '_plano', cola.pop(0)]))
        mal += bool(vivos.pop(0).wait())
    if mal: sys.exit('ha fallado algún plano')


def une():
    P = carga('plan.json')['planos']; i = carga('video.json')
    for d in P:
        k = cuantos(f"S_{d['n']}.mp4")
        if k != d['b'] - d['a']: sys.exit(f"S_{d['n']}.mp4 tiene {k} fotogramas y tendría que tener {d['b'] - d['a']}: al clip le falta duración")
    open('lista.txt', 'w').write(''.join(f"file 'S_{d['n']}.mp4'\n" for d in P))
    sp.run(FF + ['-f', 'concat', '-i', 'lista.txt', '-i', 'voz.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-r', str(i['fps']), '-c:a', 'aac', '-b:a', '256k', '-t', f"{i['dur']:.4f}", 'avatar.mp4'], check=True)
    print('avatar.mp4', cuantos('avatar.mp4'), 'fotogramas')


# ---------------------------------------------------------------- 5. comprobar los labios
def verifica(vid='avatar.mp4'):
    import cv2
    P = carga('plan.json'); cx, cy, an = P['cara']; bx = [cx - .36 * an, cy + .08 * an, cx + .36 * an, cy + .62 * an]; i = carga('video.json'); N0 = i['n']
    g = lambda f: np.frombuffer(sp.check_output(['ffmpeg', '-loglevel', 'error', '-i', f, '-vf', 'scale=540:960', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'gray', '-']), np.uint8).reshape(-1, 960, 540)
    V, O = g(vid), g('grabacion.mp4'); print('fotogramas', len(V), 'y en la grabación', len(O)); bien = len(V) >= N0; x0, y0, x1, y1 = [int(z / 2) for z in bx]
    pasa = lambda m: (lambda z: z - cv2.GaussianBlur(z, (0, 0), 12))(cv2.resize(m.astype(np.float32), (125, 110)))
    for d in P['planos']:
        if d.get('apoyo'): print(d['n'], 'plano de apoyo'); continue
        a, N = d['a'], d['b'] - d['a']; d = {**P.get('comun', {}), **d}; r = {}
        for lag in range(-4, 5):
            c = []
            for k in range(0, N, max(1, N // 24)):
                s, X, Y, _, _ = coloca(P, d, k / max(N - 1, 1)); j = a + k + lag; q = [int((X + (u - cx) * s) / 2) if e % 2 == 0 else int((Y + (u - cy) * s) / 2) for e, u in enumerate(bx)]
                if 0 <= j < len(O) and a + k < len(V): m = V[a + k][max(q[1], 0):q[3], max(q[0], 0):q[2]]; c.append(np.corrcoef(pasa(m).ravel(), pasa(O[j][y0:y1, x0:x1]).ravel())[0, 1])
            r[lag] = float(np.mean(c))
        m = max(r, key=r.get); bien &= m == 0; print(d['n'], 'desfase', m, '· parecido', round(r[0], 3), 'y con uno de más o de menos', round(max(r[-1], r[1]), 3))
    print('LABIOS BIEN' if bien else 'HAY ALGO MAL: no sigas')


if __name__ == '__main__':
    o = {'prepara': prepara, 'palabras': palabras, 'recorte': recorte, 'hondura': hondura, 'planos': planos, 'une': une, 'verifica': verifica, '_tramo': _tramo, '_plano': plano,
         'fotos': lambda n, *t: plano(n, [float(z) for z in t])}
    if len(sys.argv) < 2 or sys.argv[1] not in o: sys.exit(__doc__)
    o[sys.argv[1]](*sys.argv[2:])
