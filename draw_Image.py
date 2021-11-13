# tutorial:
# https://medium.com/analytics-vidhya/adding-logo-to-images-using-python-7d8946947baa
import os
from PIL import Image, ImageDraw, ImageFont
import time


def drawImage1(logo, name, time, days_left, flight_num, launch_date, version, details):
    font_10 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"),
                                 size=10)  # Creating multiple font-sizes using the Pillow (PIL) module
    font_15 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=15)
    font_20 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=20)
    font_25 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=25)
    font_30 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=30)
    font_40 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=40)
    font_50 = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=50)
    font = ImageFont.truetype(os.path.join("Montserrat-Regular.ttf"), size=60)

    sq_fit_size = 1000
    logo_file = logo
    logoIm = Image.open(logo_file).convert("RGBA")
    logoWidth, logoHeight = logoIm.size
    print(logoWidth)
    print(logoHeight)

    im = Image.new("RGB", (850, 750), (255, 255, 255))
    filename = im
    draw = ImageDraw.Draw(im)
    imWidth, immHeight = im.size

    ## DRAWING ##

    draw.rectangle(((0, 0), (850, 130)), fill=0, )

    draw.text((20, 10), "Upcoming -", (0, 82, 136), font_40)
    rocket_name = str(name)
    if len(rocket_name) > 25:
        draw.text((50, 50), rocket_name, (0, 82, 136), font_30)
    elif len(rocket_name) > 20:
        draw.text((50, 50), rocket_name, (0, 82, 136), font_40)
    elif len(rocket_name) > 15:
        draw.text((50, 50), rocket_name, (0, 82, 136), font_50)
    elif len(rocket_name) < 12:
        draw.text((50, 50), rocket_name, (0, 82, 136), font)

    launch_date = str(launch_date)
    draw.text((40, 200), launch_date, 0, font_20)

    if days_left > 1:
        launch_in = str(days_left) + " Days"
    else:
        launch_in = str(days_left) + " Day"
    draw.text((650, 150), launch_in, 0, font_40)

    flight_num = str(flight_num)
    draw.text((40, 300), flight_num, 0, font_20)

    current_time = str(time)
    draw.text((500, 200), current_time, 0, font_20)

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
    # print(width)
    # print(height)

    if width > sq_fit_size and height > sq_fit_size:
        if width > height:
            height = int((sq_fit_size / width) * height)
            width = sq_fit_size
        else:
            width = int((sq_fit_size / height) * width)
            height = sq_fit_size
            print("Resizing %s" % (filename))
            im = im.resize((width, height))

    im.paste(logoIm, (width - logoWidth, height - logoHeight), logoIm)
    draw.text((630, 730), version + "- Powered by Space-X API V5", 0, font_10)
    im.save('image.png')
    im.show('image.png')

# drawImage1("logotest.png", "testing", time.time(), 10, "123", time.gmtime())
