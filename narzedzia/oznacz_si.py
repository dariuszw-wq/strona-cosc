"""Znaki COSC. Dla nowej ilustracji SI podaj ścieżkę, dla zdjęcia dodaj --foto."""
import hashlib, json, shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageStat

ROOT = Path(__file__).resolve().parents[1]
REG = ROOT/'narzedzia/oznaczone-si.json'
FOTO = REG.with_name('oznaczone-foto.json')

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def mark(im, si=True):
    im = im.convert('RGB')
    w,h = im.size
    layer = Image.new('RGBA',im.size)
    draw = ImageDraw.Draw(layer)
    font = next((str(p) for p in (Path('C:/Windows/Fonts/segoeui.ttf'),
        Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')) if p.exists()), 'DejaVuSans.ttf')
    size = 2*max(1,round(min(w*.01,h*.025)))
    x,y = round(.027*w),h-round(.021*w)
    def label(text, pos, px, anchor):
        face = ImageFont.truetype(font,px)
        box = draw.textbbox(pos,text,font=face,anchor=anchor)
        light = ImageStat.Stat(im.crop(box).convert('L')).mean[0]
        ink = (22,36,76,133) if light >= 145 else (255,255,255,159)
        draw.text(pos,text,font=face,anchor=anchor,fill=ink)
    label('Centrum Obsługi Spraw Cudzoziemców',(w-x,y-size),size,'rs')
    label('cosc.org.pl',(w-x,y-5*size//24),round(size*.65),'rs')
    if si:
        label('Wygenerowano przez SI',(x,y-size//6),size//2,'ls')
    return Image.alpha_composite(im.convert("RGBA"),layer).convert("RGB")

def save_registry(path,data):
    body=json.dumps(data,indent=1,sort_keys=True)+'\n'
    if not path.exists() or path.read_text('utf8')!=body:
        path.write_text(body,'utf8')

def process(files=(),si=True):
    ai,photos=[json.loads(p.read_text('utf8')) for p in (REG,FOTO)]
    names=set(ai)|set(photos)
    explicit=set()
    for f in files:
        name=(ROOT/f).resolve().relative_to(ROOT).as_posix()
        explicit.add(name)
    for folder in ('img','assets','og'):
        for p in (ROOT/folder).rglob('*'):
            if p.suffix.lower() in ('.jpg','.jpeg','.webp'):
                names.add(p.relative_to(ROOT).as_posix())
    tagged={v:True for v in ai.values()} | {v:False for v in photos.values()}
    for name in sorted(names|explicit):
        path=(ROOT/name).resolve()
        if not path.is_relative_to(ROOT) or path.suffix.lower() not in ('.jpg','.jpeg','.png','.webp'):
            raise ValueError(name)
        current=digest(path)
        if current in tagged:
            flag=tagged[current]
            if name in explicit and flag!=si:
                raise ValueError('Użyj oryginału bez znaku: '+name)
        else:
            flag=si if name in explicit else name in ai or name.startswith('og/biblioteka/') or name.endswith('-si.jpg')
            backup=path.with_name(path.name+'.bak-si-'+current[:12])
            if not backup.exists(): shutil.copyfile(path,backup)
            with Image.open(backup) as src:
                mark(src,flag).save(path,quality=94,optimize=True)
            current=digest(path)
            tagged[current]=flag
        (photos if flag else ai).pop(name,None)
        (ai if flag else photos)[name]=current
    save_registry(REG,ai)
    save_registry(FOTO,photos)
    return ai

if __name__=='__main__':
    process([f for f in sys.argv[1:] if f!='--foto'],'--foto' not in sys.argv)
