# README'deki hareketli görüntüyü üretir (Linux: xvfb-run /usr/bin/python3.12 docs/img/gif_yap.py [tr|en]).
# Kurt sanal ekranda açılır, sahte Claude Code haberleri gönderilir, kareler toplanıp GIF yapılır.
import os, sys, json, time, glob, shutil, tempfile, threading, subprocess, urllib.request
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIL = (sys.argv[1:] or ["tr"])[0]; PORT = 47398
SAHNE = [  # (saniye, olay)
    (1.5, {"hook_event_name": "UserPromptSubmit"}),
    (4.0, {"hook_event_name": "PreToolUse", "tool_name": "Edit", "tool_input": {"file_path": "C:\\oyun\\player.gd"}}),
    (7.0, {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": {"command": "rm -rf Assets/Levels"}}),
    (11.0, {"hook_event_name": "Stop"}),
]
SURE = 17.0

gecici = tempfile.mkdtemp(); film = os.path.join(gecici, "film"); veri = os.path.join(gecici, "veri")
for d in (film, veri, os.path.join(gecici, "ev")):
    os.makedirs(d)
json.dump({"baglanti_sorma": True}, open(os.path.join(veri, "ayar.json"), "w"))
ortam = dict(os.environ, BORU_EV=os.path.join(gecici, "ev"), BORU_VERI=veri, BORU_DIL=DIL, BORU_KANCA_PORT=str(PORT),
             BORU_SHOT_SN=str(SURE), BORU_FILM=film)

def gonder():
    t0 = time.time()
    for sn, olay in SAHNE:
        time.sleep(max(0, sn - (time.time() - t0)))
        try:
            urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:%d/kanca" % PORT, data=json.dumps(olay).encode()), timeout=5).read()
        except Exception as e:
            print("gönderilemedi:", e)

threading.Thread(target=gonder, daemon=True).start()
subprocess.run([sys.executable, os.path.join(KOK, "boru.py"), "--shot", os.path.join(gecici, "son.png")], env=ortam, check=True)
import numpy as np
yollar = sorted(glob.glob(os.path.join(film, "*.png")))
zaman = [int(os.path.basename(p)[5:-4]) for p in yollar]
kareler, sureler = [], []
for i in range(0, len(yollar), 2):                       # gerçek zamanlı oynasın diye her karenin süresi kayıt anından
    a = np.array(Image.open(yollar[i]).convert("RGB")); seffaf = (a == a[0, 0]).all(axis=2)
    a[seffaf] = (243, 240, 234)                          # pencerenin saydam rengi yerine sakin bir zemin
    k = Image.fromarray(a); kareler.append(k.resize((k.width * 3 // 4, k.height * 3 // 4), Image.LANCZOS))
    sonraki = zaman[i + 2] if i + 2 < len(zaman) else zaman[i] + 1500
    sureler.append(max(60, sonraki - zaman[i]))
cikti = os.path.join(KOK, "docs", "img", "canli_kurt_%s.gif" % DIL)
paletli = [k.quantize(colors=96, method=Image.MEDIANCUT, dither=Image.NONE) for k in kareler]
paletli[0].save(cikti, save_all=True, append_images=paletli[1:], duration=sureler, loop=0, optimize=True)
shutil.rmtree(gecici)
print(cikti, len(kareler), "kare", os.path.getsize(cikti) // 1024, "KB")
