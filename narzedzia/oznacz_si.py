"""Oznacza potwierdzone ilustracje SI. Nowe pliki: python narzedzia/oznacz_si.py img/nazwa.jpg"""
from pathlib import Path
import hashlib,json,shutil,sys
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[1]
REG=ROOT/'narzedzia/oznaczone-si.json'
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def mark(im,library=False):
    im=im.convert('RGB')
    w,h=im.size
    font=next((str(p) for p in (Path('C:/Windows/Fonts/arialbd.ttf'),Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')) if p.exists()),'DejaVuSans-Bold.ttf')
    face=ImageFont.truetype(font,round(w*.024))
    draw=ImageDraw.Draw(im)
    height=max(58 if library else 0,round(w*.049))
    y=h-height
    draw.rectangle((0,y,w,h),fill='#16244c')
    draw.text((w*.48,y+height/2),'Wygenerowano przez SI',font=face,anchor='rm',fill='white')
    draw.rectangle((w*.50,y+height*.24,w*.502,y+height*.76),fill='#ed4761')
    draw.text((w*.523,y+height/2),'cosc.org.pl',font=face,anchor='lm',fill='white')
    return im

def process(files=()):
    registry=json.loads(REG.read_text('utf8')) if REG.exists() else {}
    names=set(registry)|set(files)
    names.update(p.relative_to(ROOT).as_posix() for p in (ROOT/'og/biblioteka').glob('*.jpg'))
    seen=set(registry.values())
    for name in sorted(names):
        path=(ROOT/name).resolve()
        if not path.is_relative_to(ROOT) or path.suffix.lower() not in ('.jpg','.jpeg','.png','.webp'):raise ValueError(name)
        current=digest(path)
        if current not in seen:
            backup=path.with_name(path.name+'.bak-si-'+current[:12])
            if not backup.exists():shutil.copyfile(path,backup)
            with Image.open(path) as src:
                image=mark(src,name.startswith(('og/biblioteka/','og/wiadomosc-')))
            image.save(path,quality=94,optimize=True)
            current=digest(path)
            seen.add(current)
        registry[name]=current
    body=json.dumps(registry,indent=1,sort_keys=True)+'\n'
    if not REG.exists() or REG.read_text('utf8')!=body:REG.write_text(body,'utf8')
    return registry

if __name__=='__main__':
    process(sys.argv[1:])
