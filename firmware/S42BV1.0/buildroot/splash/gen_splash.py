import math
from PIL import Image, ImageDraw, ImageFont
W,H=128,64
im=Image.new("1",(W,H),0); d=ImageDraw.Draw(im); d.fontmode="1"
# motor front view (NEMA17-like square with chamfers), centre (30,32)
cx,cy=30,32; s=21
pts=[(cx-s+5,cy-s),(cx+s-5,cy-s),(cx+s,cy-s+5),(cx+s,cy+s-5),(cx+s-5,cy+s),(cx-s+5,cy+s),(cx-s,cy+s-5),(cx-s,cy-s+5)]
d.polygon(pts,outline=1)
for dx,dy in((-1,-1),(1,-1),(1,1),(-1,1)):
    x,y=cx+dx*15,cy+dy*15; d.ellipse((x-2,y-2,x+2,y+2),outline=1)
d.ellipse((cx-3,cy-3,cx+3,cy+3),fill=1)
# closed-loop arrow: clockwise arc with a tangential arrowhead
r=10
d.arc((cx-r,cy-r,cx+r,cy+r),start=-60,end=230,fill=1)
d.arc((cx-r+1,cy-r+1,cx+r-1,cy+r-1),start=-60,end=230,fill=1)
a=math.radians(-60)               # arc start; arrow points counter-clockwise there
px,py=cx+r*math.cos(a),cy+r*math.sin(a)
tx,ty=math.sin(a),-math.cos(a)    # tangent (towards decreasing angle)
nx,ny=math.cos(a),math.sin(a)
tip=(px+tx*4,py+ty*4)
d.polygon([tip,(px+nx*3,py+ny*3),(px-nx*3,py-ny*3)],fill=1)
big=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",20)
sm=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",10)
d.text((58,6),"S42B",font=big,fill=1)
d.line((58,31,124,31),fill=1)
d.text((58,35),"CLOSED",font=sm,fill=1)
d.text((58,47),"LOOP",font=sm,fill=1)
# small tick marks after LOOP (encoder-like)
for i in range(4): d.line((92+i*5,49,92+i*5,56),fill=1)
im.save("splash_default.png")
im.convert("L").resize((W*5,H*5),Image.NEAREST).save("splash_preview.png")
