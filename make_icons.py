from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
root=Path(__file__).resolve().parent
for size in (192,512):
    img=Image.new('RGB',(size,size),'#071525')
    d=ImageDraw.Draw(img)
    pad=int(size*.08)
    d.rounded_rectangle((pad,pad,size-pad,size-pad),radius=int(size*.16),fill='#0d2b4d',outline='#f4b942',width=max(3,int(size*.018)))
    try: font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',int(size*.31))
    except: font=ImageFont.load_default()
    text='JS'
    box=d.textbbox((0,0),text,font=font)
    d.text(((size-(box[2]-box[0]))/2,(size-(box[3]-box[1]))/2-int(size*.025)),text,font=font,fill='white')
    img.save(root/f'assets/icon-{size}.png')
