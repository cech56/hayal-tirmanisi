"""Oyunu APK'nın içine hazırlar: ciftlik/ -> android/app/src/main/assets/www (three.js da içine gömülür)."""
import os, re, shutil, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
three = sys.argv[1]  # npm ile indirilen three paketinin klasörü
www = os.path.join(root, 'android/app/src/main/assets/www')
shutil.rmtree(www, ignore_errors=True); os.makedirs(www)
html = open(os.path.join(root, 'ciftlik/index.html'), encoding='utf-8').read()
html = html.replace('https://cdn.jsdelivr.net/npm/three@0.160.0/', './three/')
html = re.sub(r"<script>if\('serviceWorker'[^<]*</script>\n?", '', html)
assert 'cdn.jsdelivr.net' not in html, 'CDN adresi kaldı'
open(os.path.join(www, 'index.html'), 'w', encoding='utf-8').write(html)
for f in ['gizlilik.html', 'icon-192.png', 'icon-512.png']:
    shutil.copy(os.path.join(root, 'ciftlik', f), www)
shutil.copytree(os.path.join(root, 'ciftlik/models'), os.path.join(www, 'models'))
for rel in ['build/three.module.js', 'examples/jsm/loaders/GLTFLoader.js', 'examples/jsm/utils/SkeletonUtils.js',
            'examples/jsm/utils/BufferGeometryUtils.js', 'examples/jsm/libs/meshopt_decoder.module.js']:
    dst = os.path.join(www, 'three', rel); os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy(os.path.join(three, rel), dst)
res = os.path.join(root, 'android/app/src/main/res')
for d in ['mipmap-xxxhdpi']:
    os.makedirs(os.path.join(res, d), exist_ok=True)
    shutil.copy(os.path.join(root, 'ciftlik/icon-512.png'), os.path.join(res, d, 'ic_launcher.png'))
print('hazır:', sum(len(fs) for _, _, fs in os.walk(www)), 'dosya')
