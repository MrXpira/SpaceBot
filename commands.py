import time
from datetime import datetime
import sys
import requests
import discord
import json
import os
import pandas as pd
import plotly.express as px
from discord import channel
from discord.ext.commands import bot
from discord.ext import commands, tasks
import kaleido
from discord_slash import SlashCommand
from plotly.io import write_image

bot = commands.Bot(command_prefix='?')

#slash = SlashCommand(bot, sync_commands=True)


# @tasks.loop(hours=24)
# async def called_once_a_day():  # threading.Timer(1, checkTime).start()
#     response = requests.get("https://api.nasa.gov/planetary/apod?api_key=")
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


@bot.command(name='spacex')
@commands.cooldown(1, 15, commands.BucketType.user)
async def spcx(ctx):
    response = requests.get("https://api.spacexdata.com/v4/launches/next")
    if response.json()['upcoming']:
        if response.json()['name'] is not None:
            name = response.json()['name']
        else:
            await ctx.send("No upcoming flights")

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
        else:
            embed.set_thumbnail(
                url='https://upload.wikimedia.org/wikipedia/commons/thumb'
                    '/3/36/SpaceX-Logo-Xonly.svg/1280px-SpaceX-Logo-Xonly.svg.png')

        # makes date look nicer
        date_utc = str(date_utc)
        date_utc = date_utc[:len(date_utc) - 5] + "Z"
        if date > 0:
            if response.json()['date_precision'] == 'hour':
                date_unix = datetime.utcfromtimestamp(response.json()['date_unix'] - time.time()).strftime("%HH %MM ")
                embed.add_field(name="Launch Date:", value=date_utc, inline=True)
                embed.add_field(name="Launch In:", value=date_unix, inline=True)
            else:
                embed.add_field(name="Launch Date UTC:", value=date_utc, inline=True)
        else:
            embed.add_field(name="Launch Date:", value='NONE', inline=True)
        if response.json()['links']['webcast'] is not None:
            # Gets the link to the livestream
            embed.add_field(name='Livestream:', value=response.json()['links']['webcast'], inline=False)

            # Gets the thumbnail of the livestream
            if response.json()['links']['youtube_id']:
                embed.set_image(
                    url='https://i.ytimg.com/vi/' + response.json()['links']['youtube_id'] + '/maxresdefault.jpg')

        embed.set_footer(text="V1.0.3 - Powered by Space-X API V4 - Report any bugs to Xpira#4322",
                         icon_url="https://github.com/r-spacex/SpaceX-API")
        await ctx.channel.send(embed=embed)
    else:
        await ctx.send("No upcoming flights")


@bot.command(name='blueorigin')
@commands.cooldown(1, 15, commands.BucketType.user)
async def blorigin(ctx):
    await ctx.channel.send("lmao no")

#
# @slash.slash(description="Get the next Space X launch time and other details")
# @commands.cooldown(1, 15, commands.BucketType.user)
# async def spacex(ctx):
#     response = requests.get("https://api.spacexdata.com/v4/launches/next")
#     if response.json()['upcoming']:
#         if response.json()['name'] is not None:
#             name = response.json()['name']
#         else:
#             await ctx.send("No upcoming flights")
#
#         date = response.json()['date_unix'] - time.time()
#         date_utc = response.json()['date_utc']
#
#         if response.json()['details'] is not None:
#             details = (response.json()['details'])
#         else:
#             details = "No details yet!"
#
#         if date > 0:
#             embed = discord.Embed(title="Upcoming - " + name, description=details)
#         else:
#             embed = discord.Embed(title="Past - " + name, description=details)
#         if response.json()['links']['patch']['small'] is not None:
#             img_url = response.json()['links']['patch']['small']
#             embed.set_thumbnail(url=img_url)
#         else:
#             embed.set_thumbnail(
#                 url='https://upload.wikimedia.org/wikipedia/commons/thumb'
#                     '/3/36/SpaceX-Logo-Xonly.svg/1280px-SpaceX-Logo-Xonly.svg.png')
#
#         # makes date look nicer
#         date_utc = str(date_utc)
#         date_utc = date_utc[:len(date_utc) - 5] + "Z"
#         if date > 0:
#             if response.json()['date_precision'] == 'hour':
#                 date_unix = datetime.utcfromtimestamp(response.json()['date_unix'] - time.time()).strftime("%HH %MM ")
#                 embed.add_field(name="Launch Date:", value=date_utc, inline=True)
#                 embed.add_field(name="Launch In:", value=date_unix, inline=True)
#             else:
#                 embed.add_field(name="Launch Date UTC:", value=date_utc, inline=True)
#         else:
#             embed.add_field(name="Launch Date:", value='NONE', inline=True)
#         if response.json()['links']['webcast'] is not None:
#             # Gets the link to the livestream
#             embed.add_field(name='Livestream:', value=response.json()['links']['webcast'], inline=False)
#
#             # Gets the thumbnail of the livestream
#             if response.json()['links']['youtube_id']:
#                 embed.set_image(
#                     url='https://i.ytimg.com/vi/' + response.json()['links']['youtube_id'] + '/maxresdefault.jpg')
#
#         embed.set_footer(text="V1.0.3 - Powered by Space-X API V4 - Report any bugs to Xpira#4322",
#                          icon_url="https://github.com/r-spacex/SpaceX-API")
#         await ctx.channel.send(embed=embed)
#     else:
#         await ctx.send("No upcoming flights")
#
#
# @slash.slash(description="Gives current International Space Station location")
# @commands.cooldown(1, 30, commands.BucketType.user)
# async def iss(ctx):
#     url = "http://api.open-notify.org/iss-now.json"
#     response = requests.get("http://api.open-notify.org/iss-now.json")
#
#     df = pd.read_json(url)
#     df['latitude'] = df.loc['latitude', 'iss_position']
#     df['longitude'] = df.loc['longitude', 'iss_position']
#     df.reset_index(inplace=True)
#
#     df = df.drop(['index', 'message'], axis=1)
#
#     fig = px.scatter_geo(df, lat='latitude',
#                          lon='longitude')
#
#     if not os.path.exists("images"):
#         os.mkdir("images")
#
#     image = fig.write_image("fig1.png")
#     with open('fig1.png', 'rb') as f:
#         picture = discord.File(f)
#     await ctx.send("The International Space Station is currently at: \n"
#                    "Latitude: " + response.json()['iss_position']['latitude'] + "\n" +
#                    "Longitude: " + response.json()['iss_position']['longitude'], file=picture)
#
#     print("Got ISS location")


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


bot.run('')

# discord bot code - https://realpython.com/how-to-make-a-discord-bot-python/

# help with api stuff - https://www.dataquest.io/blog/python-api-tutorial/

# iss and map https://www.youtube.com/watch?v=R6CCTuHast0

# https://stackoverflow.com/questions/37241892/export-pdf-using-plotly-python

# https://stackoverflow.com/questions/46087253/cooldown-for-command-on-discord-bot-python

# discord bot code - https://realpython.com/how-to-make-a-discord-bot-python/

# help with api stuff - https://www.dataquest.io/blog/python-api-tutorial/
