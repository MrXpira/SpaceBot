# tutorial:
# https://medium.com/analytics-vidhya/adding-logo-to-images-using-python-7d8946947baa
import cv2
import numpy as np
import matplotlib.pyplot as plt
import cv2
import numpy as np

import os
from PIL import Image, ImageDraw, ImageFont

font_10 = ImageFont.truetype(os.path.join("font.ttf"),size=10)  # Creating multiple font-sizes using the Pillow (PIL) module
font_15 = ImageFont.truetype(os.path.join("font.ttf"), size=15)
font_20 = ImageFont.truetype(os.path.join("font.ttf"), size=20)
font_25 = ImageFont.truetype(os.path.join("font.ttf"), size=25)
font_30 = ImageFont.truetype(os.path.join("font.ttf"), size=30)
font_40 = ImageFont.truetype(os.path.join("font.ttf"), size=40)
font_50 = ImageFont.truetype(os.path.join("font.ttf"), size=50)
font = ImageFont.truetype(os.path.join("font.ttf"), size=60)

sq_fit_size = 1000
logo_file = 'logo.png'
# logo_f9_file = 'x.png'
logoIm = Image.open(logo_file).convert("RGBA")
# logoIm2 = Image.open(logo_f9_file).convert("RGBA")
logoWidth, logoHeight = logoIm.size
# logoWidth2, logoHeight2 = logoIm2.size
# logoIm2 = logoIm2.resize((int(1024/5), int(389/5)))
print(logoWidth)
print(logoHeight)

filename = ('download.png')
im = Image.open(filename).convert("RGBA")
im = Image.new("RGB", (850, 750), (255, 255, 255))
draw = ImageDraw.Draw(im)
imWidth, immHeight = im.size

draw.rectangle(((0, 0), (850, 130)), fill=0, )

rocket_name = "Starlink"
if len(rocket_name) > 20:
    draw.text((80, 130 / 2), rocket_name, (0, 82, 136), font_30)
elif len(rocket_name) > 15:
    draw.text((80, 130 / 2), rocket_name, (0, 82, 136), font_40)
elif len(rocket_name) > 10:
    draw.text((80, 130 / 2), rocket_name, (0, 82, 136), font_50)
elif len(rocket_name) < 10:
    draw.text((80, 130 / 2), rocket_name, (0, 82, 136), font)


launch_date = "- Launch Date"
draw.text((40, 200), launch_date, 0, font_25)
launch_in = "- Launch In"
draw.text((40, 250), launch_in, 0, font_25)
flight_num = "- Flight Num"
draw.text((40, 300), flight_num, 0, font_25)
current_time = "- Current Time UTC"
draw.text((500, 200), current_time, 0, font_25)
details = 'Inspiration4 is the world’s first all-civilian mission to space. The mission will be commanded by Jared Isaacman, the 37-year-old founder and Chief Executive Officer of Shift4 Payments and an accomplished pilot and adventurer. Inspiration4 will leave Earth from Kennedy Space Center’s historic Launch Complex 39A, the embarkation point for Apollo and Space Shuttle missions, and travel across a low earth orbit on a multi-day journey that will continually eclipse more than 90% of the earth’s population. Named in recognition of the four-person crew that will raise awareness and funds for St. Jude Children’s Research Hospital, this milestone represents a new era for human spaceflight and exploration.'
details = details.split(sep=' ')
i = 0
counter = 0
num_of_lines = 0
for x in details:
    print("x = " + x)
    print(i)
    if i == 9:
        details[counter] = x + "\n"
        num_of_lines += 1
        print("isequal")
        i = 0
    i += 1
    counter += 1
details_spaced = " "
for x in details:
    details_spaced += x + " "
print(details)
print(details_spaced)
print("Num of lines = " + str(num_of_lines))
if num_of_lines > 10:
    draw.multiline_text((40, 500), details_spaced, 0, font_10)
else:
    draw.multiline_text((40, 600), details_spaced, 0, font_10)


width, height = im.size
print(width)
print(height)

if width > sq_fit_size and height > sq_fit_size:
    if width > height:
        height = int((sq_fit_size / width) * height)
        width = sq_fit_size
    else:
        width = int((sq_fit_size / height) * width)
        height = sq_fit_size
        print("Resizing %s"% (filename))
        im = im.resize((width, height))

im.paste(logoIm, (width - logoWidth, height - logoHeight), logoIm)
# im.paste(logoIm2, (width - logoWidth, 45), logoIm2)

# def trans_paste(fg_img,bg_img,alpha=1.0,box=(0,0)):
#     fg_img_trans = Image.new("RGBA",fg_img.size)
#     fg_img_trans = Image.blend(fg_img_trans,fg_img,alpha)
#     bg_img.paste(fg_img_trans,box,fg_img_trans)
#     return bg_img
#
# # logoIm = Image.open("bg.png")
# # im = Image.open("fg.png")
# p = trans_paste(logoIm,im,1,(width - logoWidth, height - logoHeight))

im.save('image.png')
im.show('image.png')
