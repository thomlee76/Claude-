import json,sys,os,re,subprocess,wave,warnings
warnings.filterwarnings('ignore')
import numpy as np
from piper import PiperVoice
HERE=os.path.dirname(os.path.abspath(__file__))
V=PiperVoice.load(os.environ.get('PIPER_MODEL',os.path.join(HERE,'ru_RU-irina-medium.onnx')))
SR=V.config.sample_rate
PRON=[("Claude Code","Клод Код"),("Claude","Клод"),("Whiteboards","Вайтбордс"),("Sheets","Шитс"),("Gmail","Джимейл"),("Outlook","Аутлук"),
 ("Apple Watch","Эппл Вотч"),("watchOS","вотч о-эс"),("iPhone","Айфон"),("Canva","Канва"),("Figma","Фигма"),("Notion","Ноушн"),("Asana","Асана"),("Slack","Слак"),
 ("Excel","Эксель"),("PDF","пэ-дэ-эф"),("CSV","си-эс-ви"),(".xlsx","икс-эл-эс-икс"),("xlsx","икс-эл-эс-икс"),("Google Sheets","Гугл Шитс"),("Google","Гугл"),
 ("Microsoft 365","Майкрософт триста шестьдесят пять"),("Microsoft","Майкрософт"),("Exchange Online","Эксчейндж Онлайн"),("Marketplace","Маркетплейс"),
 ("Remote Control","Ремоут Контрол"),("GitHub","Гитхаб"),("Mac","Мак"),("Windows","Виндоус"),("Linux","Линукс"),("Wi-Fi","вай-фай"),
 ("Docs","Докс"),("Slides","Слайдс"),("Design","Дизайн"),("Data","Дата"),("Dashboards","Дэшбордс"),("Move to Claude","Мув ту Клод"),("ZIP","зип"),
 ("Run in background","Ран ин бэкграунд"),("/tasks","слэш таскс"),("/loop","слэш луп"),("/remote-control","слэш ремоут контрол"),("Esc","эскейп"),
 ("SMC Almaty","Сеул Медикал Центр в Алматы"),("SMC","Сеул Медикал Центр"),("SG Healthcare","Эс-Джи Хелскеа"),("Manufacturing","Мэнюфэкчуринг"),
 ("Settings","Сеттингс"),("Code","Код"),("Sessions with no folder","Сешнс виз ноу фолдер"),("New session","Нью сешн"),("Install as app","Инсталл эз эпп"),
 ("Interactive","Интерактив"),("Team","Тим"),("Enterprise","Энтерпрайз"),("Max","Макс"),("Pro","Про"),("cron","крон"),("AI","эй-ай"),("ECOUNT","Икаунт"),("IMAP","ай-мап"),
 ("N5","эн пять"),("KZT","тенге"),("RUB","рублей"),("USD","долларов"),("KZ","Казахстан"),("RU","Россия"),("UZ","Узбекистан"),("PE","Перу"),("CO","Колумбия"),("Data","Дата")]
def spoken(t):
    for a,b in PRON: t=re.sub(r'(?<![A-Za-zА-Яа-я])'+re.escape(a)+r'(?![A-Za-zА-Яа-я])',b,t)
    return t.replace('«','').replace('»','').replace('—',',').replace('→',',')
def tts(text):
    import io
    buf=io.BytesIO()
    with wave.open(buf,'wb') as w: V.synthesize_wav(text,w)
    buf.seek(0)
    with wave.open(buf) as r: a=np.frombuffer(r.readframes(r.getnframes()),dtype=np.int16).astype(np.float32)/32768
    return a
def main(jp,outdir):
    Vd=json.load(open(jp,encoding='utf-8')); fr=os.path.join(outdir,'frames'); os.makedirs(fr,exist_ok=True)
    subprocess.run(['node',os.path.join(HERE,'render.js'),jp,fr],check=True)
    beats=[b for sc in Vd['scenes'] for b in sc['beats']]
    XF=0.3; PAD_PRE=0.25; PAD_POST=0.45
    auds=[tts(spoken(b.get('say',b['sub'])) ) for b in beats]
    durs=[PAD_PRE+len(a)/SR+PAD_POST+(0.6 if i==0 else 0) for i,a in enumerate(auds)]
    durs[-1]+=1.2
    starts=[];t=0
    for d in durs: starts.append(t); t+=d-XF
    total=t+XF
    mix=np.zeros(int(total*SR)+SR,dtype=np.float32)
    for s,a,i in zip(starts,auds,range(len(auds))):
        o=int((s+PAD_PRE+(0.6 if i==0 else 0))*SR); mix[o:o+len(a)]+=a
    mix=np.clip(mix[:int(total*SR)]*0.95,-1,1)
    wp=os.path.join(outdir,'voice.wav')
    with wave.open(wp,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes())
    # video: xfade chain
    args=['ffmpeg','-v','error','-y']
    for i,d in enumerate(durs): args+=['-loop','1','-framerate','24','-t',f'{d:.3f}','-i',os.path.join(fr,f'b{i:03d}.png')]
    args+=['-i',wp]
    fc=[];prev='[0:v]';acc=durs[0]
    for i in range(1,len(durs)):
        off=acc-XF; lab=f'[v{i}]'; fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}'); prev=lab; acc=acc+durs[i]-XF
    fc.append(f'{prev}format=yuv420p[vout]')
    args+=['-filter_complex',';'.join(fc),'-map','[vout]','-map',f'{len(durs)}:a','-c:v','libx264','-preset','medium','-crf','28','-tune','stillimage','-r','24',
           '-c:a','aac','-b:a','64k','-ar','48000','-ac','1','-movflags','+faststart','-shortest',os.path.join(outdir,Vd['id']+'.mp4')]
    subprocess.run(args,check=True)
    os.replace(os.path.join(fr,'poster.jpg'),os.path.join(outdir,Vd['id']+'.jpg'))
    print(Vd['id'],'duration',round(total,1),'s, beats',len(beats))
if __name__=='__main__': main(sys.argv[1],sys.argv[2])
