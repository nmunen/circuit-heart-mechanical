"""Regenerate the 16-color dial and 10:10:37 layout sample with Pillow."""
from PIL import Image, ImageDraw, ImageFont
from math import sin, cos, pi
from pathlib import Path
import os

os.chdir(Path(__file__).parent)
im = Image.new('P', (260,260))
im.putpalette(bytes.fromhex('aaaaaa ffffff 555555 000000 000055 0055aa ffaa55 ffffaa  aa5500 555500 005555 005500 55aa55 55aaaa 55ffaa aaaa55'))
d = ImageDraw.Draw(im)
def circle(x,y,r,color):
    d.ellipse((x-r,y-r,x+r,y+r),color)

def label(x,y,text,font,size,color):
    f=ImageFont.truetype(font,size)
    d.text((x,y),text,color,font=f,anchor='mm')

for y in range(260):
    for x in range(y%2,260,2):
        im.putpixel((x,y),1)
for r,k in [(126,2),(124,1),(115,2)]:
    d.ellipse((130-r,130-r,130+r,130+r),outline=k)
for j in range(60):
    a=j*pi/30
    def pos(r):
        return round(130+sin(a)*r),round(130-cos(a)*r)
    d.line([pos(123),pos(107 if j%5==0 else 117)],4 if j%5==0 else 2,3 if j%5==0 else 1)
for x,y,num in [(130,40,'12'),(38,130,'9'),(222,130,'3')]:
    label(x,y,num,'times.ttf',26,4)
label(130,77,'pebble round','arialbd.ttf',14,4)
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
d.rectangle((105,207,155,215),3)
for j in range(6):
    circle(110+8*j,211,3,2)
    circle(110+8*j,211,2,10)
im.save('resources/images/dial.png',bits=4)
for j in range(6):
    if 37 & (32>>j): circle(110+8*j,211,2,14)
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
im.save('sample.png')
