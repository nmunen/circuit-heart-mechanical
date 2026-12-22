"""Regenerate the 16-color dial and 10:10:37 layout sample with Pillow."""
from PIL import Image, ImageDraw, ImageFont
from math import sin, cos, pi
from pathlib import Path
import os

os.chdir(Path(__file__).parent)
im = Image.new('P', (260,260))
im.putpalette(bytes.fromhex('aaaaaa ffffff 555555 000000 000055 0055ff ffaa00 ffffaa  aa5500 555500 005500 5555aa 55aa55 55aaaa 55ff55 ffaa55'))
d = ImageDraw.Draw(im)
def circle(x,y,r,color):
    d.ellipse((x-r,y-r,x+r,y+r),color)

def label(x,y,text,font,size,color):
    f=ImageFont.truetype(font,size)
    d.text((x,y),text,color,font=f,anchor='mm')

im.paste(1,(0,0,260,260))
for y in range(260):
    for x in range(2*(y%2),260,4):
        im.putpixel((x,y),0)
for r,k in [(126,2),(124,1),(115,2)]:
    d.ellipse((130-r,130-r,130+r,130+r),outline=k)
for j in range(60):
    a=j*pi/30
    def pos(r):
        return round(130+sin(a)*r),round(130-cos(a)*r)
    d.line([pos(123),pos(107 if j%5==0 else 117)],4 if j%5==0 else 2,3 if j%5==0 else 1)
for x,y,num in [(130,40,'12'),(38,130,'9'),(222,130,'3')]:
    label(x,y,num,'times.ttf',26,4)
# Render the wordmark at 4x and map edge coverage to the dial palette.
logo=Image.new('L',(640,112))
ImageDraw.Draw(logo).text((320,56),'pebble round',255,
                          font=ImageFont.truetype('georgia.ttf',68),anchor='mm')
logo=logo.resize((160,28),Image.Resampling.LANCZOS)
for y in range(28):
    for x in range(160):
        coverage=logo.getpixel((x,y))
        if coverage >= 40:
            im.putpixel((50+x,63+y),4 if coverage >= 145 else 11 if coverage >= 85 else 0)
blank=im.copy()
for r,k in [(46,2),(45,7),(44,6),(43,8),(42,3),(39,10)]:
    circle(130,188,r,k)
d.arc((89,147,171,229),10,160,7,2)
d.arc((91,149,169,227),187,345,3,3)
for sign in [-1,1]:
    def line(points,k,w=1):
        d.line([(130+sign*x,188+y) for x,y in points],k,w)
    for j in range(-2,3):
        y=5*j-5
        line([(14,y),(21,y),(21+abs(3*j),y+3*j),(34,y+3*j)],15)
        line([(14,y),(19,y)],7,3)
        line([(16,y),(17,y)],2,3)
    for j in range(-2,3):
        x=5*j
        line([(x,sign*14-5),(x,sign*20-5),(x+4,sign*24-5)],12)
        line([(x,sign*14-5),(x,sign*19-5)],7,3)
    for x,y in [(26,-21),(29,-13),(23,-5),(29,11),(14,-29),(32,3)]:
        circle(130+sign*x,188+y,2,6)
        circle(130+sign*x,188+y,1,3)
    for x,y,k in [(30,-5,3),(25,5,8),(20,-23,8),(23,14,3),(6,-29,3)]:
        line([(x-4,y+1),(x+4,y+1)],3,5)
        line([(x-4,y),(x+4,y)],0,4)
        line([(x-2,y),(x+2,y)],k,4)
d.rectangle((115,168,146,199),3)
d.rectangle((115,168,144,197),3,2)
circle(119,172,1,6)
# Subtle laser markings beside the pin-one indicator.
for y, spans in [(181, [(121,125),(127,130),(132,138)]),
                 (185, [(121,123),(125,129),(131,134)])]:
    for left, right in spans:
        d.line((left,y,right,y),2)
board=im.crop((84,142,177,235))
def variant(name,r,cy,x0,step,y,led):
    global im,d
    im=blank.copy()
    d=ImageDraw.Draw(im)
    if r>46:
        # Leave the bottom index visible beyond the bezel.
        for yy in range(237,246):
            for xx in range(128,133):
                im.putpixel((xx,yy),0 if xx%4==2*(yy%2) else 1)
    diameter=2*r+1
    mask=Image.new('L',(diameter,diameter))
    ImageDraw.Draw(mask).ellipse((0,0,2*r,2*r),255)
    im.paste(board.resize(mask.size,Image.Resampling.NEAREST),(130-r,cy-r),mask)
    for j in range(6):
        circle(x0+step*j,y,led,2)
        circle(x0+step*j,y,led-1,3)
    im.save('resources/images/'+name+'.png',bits=4)
    for j in range(6):
        if 37 & (32>>j): circle(x0+step*j,y,led,14)
    return sample()

def sample():
    global im
    for a,l,w in [(610*pi/360,74,6),(pi/3,110,4)]:
        def rot(x,y):
            return round(130+x*cos(a)-y*sin(a)),round(130+x*sin(a)+y*cos(a))
        pts=[rot(0,-l),rot(w,-l//3),rot(2,9),rot(-2,9),rot(-w,-l//3)]
        d.polygon(pts,4)
        d.polygon(pts[:3]+[rot(0,9)],5)
    for r,k in [(6,3),(4,6),(2,3)]: circle(130,130,r,k)
    im=im.convert('RGBA')
    mask=Image.new('L',im.size)
    ImageDraw.Draw(mask).ellipse((0,0,259,259),255)
    im.putalpha(mask)
    return im

sheet=Image.new('RGBA',(804,260))
for i,args in enumerate([('small',36,188,115,6,206,2),
                         ('dial',46,188,110,8,211,3),
                         ('large',53,191,105,10,217,4)]):
    frame=variant(*args)
    if i==0: frame.save('sample.png')
    sheet.paste(frame,(i*272,0))
sheet.save('sizes.png')
