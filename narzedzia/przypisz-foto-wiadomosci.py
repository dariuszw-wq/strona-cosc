"""COSC. Preferuj zdjęcie przypisane do tekstu. Dopasowanie tematyczne dla nowych wpisów."""
from pathlib import Path
import json,re,shutil,runpy
ROOT=Path(__file__).resolve().parents[1]
SCENY=[
 ('kościoł|związk.*wyznaniow','legislacja-2'),
 ('obywatelstw.*polski|polski.*obywatelstw','legislacja-1'),
 ('minimaln.*wynagrodz|płac.*minimaln|wynagrodz','rynek-1'),
 ('kierowc|przewóz osób|przewozu osób','powrot-5'),
 ('autobus|autokar','bezpieczenstwo-6'),
 ('ciężarów|chłodni','bezpieczenstwo-3'),
 ('restauracj|gastronomi','kontrola-3'),
 ('biometr|\\bees\\b|etias','bezpieczenstwo-5'),
 ('paszport|fałsz|podrob','bezpieczenstwo-4'),
 ('kart.*pobytu','powrot-4'),
 ('wizow|wizę|wiza','bezpieczenstwo-9'),
 ('sąd|\\bnsa\\b|\\bwsa\\b|wyrok|tsue','orzecznictwo-1'),
 ('stref.*buforow|granic.*białoru','bezpieczenstwo-2'),
 ('odmow.*wjazd','bezpieczenstwo-7'),
 ('zakaz.*wjazd','powrot-10'),
 ('deportac|powrotow|frontex','powrot-1'),
 ('powrocie|powrotu|wyjazd','powrot-6'),
 ('zatrudn|pracodawc|zezwolen.*prac','kontrola-1'),
 ('cyfrow|online|\\bmos\\b|elektroniczn','legislacja-5'),
 ('projekt|sejm|senat|ustaw','legislacja-3'),
 ('tygodni','legislacja-4'),
 ('wniosek|wniosku','powrot-2')]
def dobierz(item):
    for pattern,scene in SCENY:
        if re.search(pattern,item['title'],re.I):
            return '/og/biblioteka/'+scene+'.jpg'
    return '/og/biblioteka/'+{'Orzecznictwo':'orzecznictwo-2','Legislacja':'legislacja-3','Rynek pracy':'kontrola-6','Bezpieczeństwo':'bezpieczenstwo-1'}.get(item['category'],'urzedy-1')+'.jpg'
def main():
    photos=json.loads((ROOT/'narzedzia/portal-images.json').read_text('utf8'))
    for key,src in photos.items():
        dest=ROOT/'og'/('wiadomosc-'+key+'.jpg')
        source=ROOT/src.lstrip('/')
        if dest.exists() and source.suffix=='.jpg' and source.read_bytes()!=dest.read_bytes():
            shutil.copyfile(source,dest)
    runpy.run_path(str(ROOT/'narzedzia/oznacz_si.py'))['process']()
if __name__=='__main__':main()
