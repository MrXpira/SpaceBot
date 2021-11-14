import shutil
import time
from datetime import datetime
import sys
import requests
import discord
import json
import os
import pandas as pd
import plotly.express as px
import slash as slash
from discord import channel
from discord.ext.commands import bot
from discord.ext import commands, tasks
import kaleido
from discord_slash import SlashCommand
from plotly.io import write_image
import draw_Image

version = "V2.0.0"

bot = commands.Bot(command_prefix='?')

slash = SlashCommand(bot, sync_commands=True)

with open("token.txt", "rt") as myfile:
    TOKEN = str(myfile.readline())
    KEY1 = str(myfile.readline())
    myfile.close()


# @tasks.loop(hours=24)
# async def called_once_a_day():  # threading.Timer(1, checkTime).start()
#     response = requests.get("https://api.nasa.gov/planetary/apod?api_key=" + KEY1)
#     target_channel_id = 798166222964785163
#
#     message_channel = bot.get_channel(target_channel_id)
#     print(f"Got channel {message_channel}")
#     await message_channel.send(response.json()['title'])
#     await message_channel.send(response.json()['url'])
#     await message_channel.send("Date: " + response.json()['date'] + "\n" + response.json()['explanation'])
#     try:
#         if response.json()['copyright']:
#             await message_channel.send("Copyright: " + response.json()['copyright'])
#     except KeyError:
#         await message_channel.send("Copyright: Not given")
#
#
# @called_once_a_day.before_loop
# async def before():
#     await bot.wait_until_ready()
#     print("Finished waiting")
# called_once_a_day.start()


def spacex_data():

    response = requests.get('https://api.spacexdata.com/v5/launches/next')
    d = draw_Image
    if response.json()['upcoming']:
        if response.json()['links']['patch']['small'] is not None:
            print("copyimage")
            img_url = response.json()['links']['patch']['small']
            # Set decode_content value to True, otherwise the downloaded image file's size will be zero.
            filename = img_url.split("/")[-1]
            response.raw.decode_content = True
            # Open a local file with wb ( write binary ) permission.
            with open(filename, 'wb') as f:
                shutil.copyfileobj(response.raw, f)
        logo = 'logotest.png'
        if response.json()['name'] is not None:
            name = response.json()['name']

        date = response.json()['date_unix'] - time.time()
        date_utc = response.json()['date_utc']

        if response.json()['details'] is not None:
            details = (response.json()['details'])
        else:
            details = "No details yet!"

        if date > 0:
            embed = discord.Embed(title="Upcoming - " + name, description=details)
        else:
            embed = discord.Embed(title="Past - " + name, description=details)
        if response.json()['links']['patch']['small'] is not None:
            img_url = response.json()['links']['patch']['small']
            embed.set_thumbnail(url=img_url)
        for x in response.json()['cores']:
            for k, v in x.items():
                if k == 'flight':
                    flight = v
                if k == 'reused':
                    reused = v
        # makes date look nicer
        date_utc = str(date_utc)
        date_utc = date_utc[:len(date_utc) - 5] + "Z"

        if date > 86400:  # 24 hours
            embed.add_field(name="Launch Date - UTC:", value=date_utc, inline=True)

        elif date < 86400:  # 24 hours
            if response.json()['date_precision'] == 'hour':
                date_unix = datetime.utcfromtimestamp(response.json()['date_unix'] - time.time()).strftime("%HH %MM")
                embed.add_field(name="Launch Date:", value=date_utc, inline=True)
                embed.add_field(name="Launch In:", value=date_unix, inline=True)
            elif date < 0:
                embed.add_field(name="Launch Date:", value='NONE', inline=True)

        if response.json()['links']['webcast'] is not None:
            # Gets the link to the livestream
            embed.add_field(name='Livestream:', value=response.json()['links']['webcast'], inline=False)

            # Gets the thumbnail of the livestream
            if response.json()['links']['youtube_id']:
                embed.set_image(
                    url='https://i.ytimg.com/vi/' + response.json()['links']['youtube_id'] + '/maxresdefault.jpg')

        embed.set_footer(text=version + " - Powered by Space-X API V5 - Report any bugs to Xpira#4322",
                         icon_url="https://github.com/r-spacex/SpaceX-API")
        days_left = int((date/60/60/24)+.5)

        response_launches = requests.get('https://api.spacexdata.com/v4/launchpads')
        flight_num = response.json()['flight_number']
        pad_id = response.json()['launchpad']
        print([pad_id])

        # GETS LAUNCH PAD
        # https://www.reddit.com/r/learnpython/comments/6mjwor/parse_through_a_list_of_dictionaries_in_python_to
        for x in response_launches.json():
            for k, v in x.items():
                if k == 'name':
                    name = v
                if k == 'locality':
                    area = v
                if k == 'id':
                    if pad_id == v:
                        break

        d.drawImage1(logo=logo, name=response.json()['name'], time_utc=date_utc, days_left=days_left, flight_num=flight_num,
                     launch_date=123, version=version, details=details, pad=name, area=area, reused=reused, flight=flight)
        return embed


@bot.command(name='spacex')
@commands.cooldown(1, 15, commands.BucketType.user)
async def spacex(ctx):
    await ctx.channel.send(embed=spacex_data())


@bot.command(name='blueorigin')
@commands.cooldown(1, 15, commands.BucketType.user)
async def bl_origin(ctx):
    await ctx.channel.send("lmao no")


@slash.slash(description="Get the next Space X launch time and other details")
@commands.cooldown(1, 15, commands.BucketType.user)
async def spacex(ctx):
    await ctx.channel.send(embed=spacex_data())


@slash.slash(description="Gives current International Space Station location")
@commands.cooldown(1, 30, commands.BucketType.user)
async def iss(ctx):
    url = "http://api.open-notify.org/iss-now.json"
    response = requests.get("http://api.open-notify.org/iss-now.json")

    df = pd.read_json(url)
    df['latitude'] = df.loc['latitude', 'iss_position']
    df['longitude'] = df.loc['longitude', 'iss_position']
    df.reset_index(inplace=True)

    df = df.drop(['index', 'message'], axis=1)

    fig = px.scatter_geo(df, lat='latitude',
                         lon='longitude')

    if not os.path.exists("images"):
        os.mkdir("images")

    image = fig.write_image("fig1.png")
    with open('fig1.png', 'rb') as f:
        picture = discord.File(f)
    await ctx.send("The International Space Station is currently at: \n"
                   "Latitude: " + response.json()['iss_position']['latitude'] + "\n" +
                   "Longitude: " + response.json()['iss_position']['longitude'], file=picture)

    print("Got ISS location")


@bot.command(name='iss')
@commands.cooldown(1, 30, commands.BucketType.user)
async def space(ctx):
    url = "http://api.open-notify.org/iss-now.json"
    response = requests.get("http://api.open-notify.org/iss-now.json")

    df = pd.read_json(url)
    df['latitude'] = df.loc['latitude', 'iss_position']
    df['longitude'] = df.loc['longitude', 'iss_position']
    df.reset_index(inplace=True)

    df = df.drop(['index', 'message'], axis=1)

    fig = px.scatter_geo(df, lat='latitude',
                         lon='longitude')

    if not os.path.exists("images"):
        os.mkdir("images")

    image = fig.write_image("fig1.png")
    with open('fig1.png', 'rb') as f:
        picture = discord.File(f)
    await ctx.send("The International Space Station is currently at: \n"
                   "Latitude: " + response.json()['iss_position']['latitude'] + "\n" +
                   "Longitude: " + response.json()['iss_position']['longitude'], file=picture)

    print("Got ISS location")


bot.run(TOKEN)

# discord bot code - https://realpython.com/how-to-make-a-discord-bot-python/

# help with api stuff - https://www.dataquest.io/blog/python-api-tutorial/

# iss and map https://www.youtube.com/watch?v=R6CCTuHast0

# https://stackoverflow.com/questions/37241892/export-pdf-using-plotly-python

# https://stackoverflow.com/questions/46087253/cooldown-for-command-on-discord-bot-python

# discord bot code - https://realpython.com/how-to-make-a-discord-bot-python/

# help with api stuff - https://www.dataquest.io/blog/python-api-tutorial/
