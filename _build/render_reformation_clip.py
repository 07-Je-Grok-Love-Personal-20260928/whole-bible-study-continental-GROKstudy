"""Render the optional, silent four-stop history recap with Pillow and FFmpeg."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

OUT = Path(__file__).resolve().parents[1] / "assets" / "media"
OUT.mkdir(exist_ok=True)
FONT = next((path for path in ("C:/Windows/Fonts/msyh.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc") if Path(path).is_file()), None)
if FONT is None:
    raise RuntimeError("Install Microsoft YaHei or Noto Sans CJK to render the recap")
styles = {size: ImageFont.truetype(FONT, size) for size in (18, 22, 29, 49)}
stops = [
    ("1517","维滕贝格","赎罪券争论公开传播","赦罪根据谁的应许？", (257,128)),
    ("1561","图尔奈","信徒在压力下写下告白","怎样向人说明所信？", (76,240)),
    ("1563","海德堡","要理问答进入教会与家庭","怎样教导罪、救恩与感恩？", (214,320)),
    ("1618–1619","多德雷赫特","大会回应五项救恩争议","谁开始、成就并保守救恩？", (118,133))
]
W, H, FPS, HOLD = 720, 406, 24, 4
process = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error",
    "-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
    "-c:v","libx264","-crf","24","-pix_fmt","yuv420p","-an","-movflags","+faststart",
    str(OUT / "reformation-recap.mp4")],stdin=subprocess.PIPE)
with process.stdin as pipe:
    for i,(year,place,event,question,(x,y)) in enumerate(stops):
        for frame in range(FPS*HOLD):
            im = Image.new("RGB", (W,H),"#18252d")
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((24,84,303,351),radius=16,fill="#253b40",outline="#527576",width=2)
            d.polygon([(25,85),(127,85),(110,120),(112,149),(74,177),(25,191)],fill="#31596c")
            d.line([p[-1] for p in stops],fill="#a6aaa0",width=2)
            for n,(_,_,_,_,(a,b)) in enumerate(stops):
                r=8 if n==i else 5
                d.ellipse((a-r,b-r,a+r,b+r),fill="#e5bd84" if n==i else "#93bfaa")
            radius=12+min(frame,16)
            d.ellipse((x-radius,y-radius,x+radius,y+radius),outline="#e5bd84",width=2)
            d.text((27,26),"改教四站  /  时间与地点",font=styles[22],fill="#a9c9be")
            d.text((332,101),year,font=styles[29],fill="#e5bd84")
            d.text((329,146),place,font=styles[49],fill="#fff1db")
            d.text((333,224),event,font=styles[22],fill="#dbebe4")
            d.text((333,275),question,font=styles[22],fill="#e5bd84")
            d.line((26,376,694,376),fill="#586e70",width=3)
            d.line((26,376,26+round(668*(i*FPS*HOLD+frame+1)/(len(stops)*FPS*HOLD)),376),fill="#e5bd84",width=3)
            if i == 0 and frame == 20:
                im.save(OUT / "reformation-recap.webp", "WEBP", quality=81)
            pipe.write(im.tobytes())
if process.wait():
    raise SystemExit("FFmpeg failed")
