import time
from datetime import datetime
import threading
import discord
import requests
import asyncio
import time
import requests
import discord
import json
import os

client = discord.Client()


async def scrubbed():
    target_channel_id = 798163383681548298
    message_channel = client.get_channel(target_channel_id)
    await message_channel.send('*In testing* -- Possibly Scrubbed')


async def getdata():
    await client.wait_until_ready()

    # get channel 'spacex-updates'
    target_channel_id = 798163383681548298
    message_channel = client.get_channel(target_channel_id)

    response = requests.get("https://api.spacexdata.com/v4/launches/next")

    img_url = response.json()['links']['patch']['small']
    name = response.json()['name']

    if response.json()['details'] is not None:
        details = (response.json()['details'])
    else:
        details = "No details yet!"
    embed = discord.Embed(title="Upcoming - " + name, description=details)

    if response.json()['links']['patch']['small'] is not None:
        img_url = response.json()['links']['patch']['small']
        embed.set_thumbnail(url=img_url)
    else:
        embed.set_thumbnail(
            url='https://upload.wikimedia.org/wikipedia/commons/thumb/3/'
                '36/SpaceX-Logo-Xonly.svg/1280px-SpaceX-Logo-Xonly.svg.png')

    date_utc = str(response.json()['date_utc'])
    date_utc = date_utc[:len(date_utc) - 5] + "Z"

    if response.json()['date_precision'] == 'hour':
        date_unix = datetime.utcfromtimestamp(response.json()['date_unix'] - time.time()).strftime("%HH %MM ")
        embed.add_field(name="Launch Date:", value=date_utc, inline=True)
        embed.add_field(name="Launch In:", value=date_unix, inline=True)
    else:
        embed.add_field(name="Launch Date UTC:", value=date_utc, inline=True)

    if response.json()['links']['webcast'] is not None:
        # Gets the link to the livestream
        embed.add_field(name='Livestream:', value=response.json()['links']['webcast'], inline=False)

        # Gets the thumbnail of the livestream
        if response.json()['links']['youtube_id']:
            embed.set_image(
                url='https://i.ytimg.com/vi/' + response.json()['links']['youtube_id'] + '/maxresdefault.jpg')

    # https://orbitingweb.com/blog/view-youtube-thumbnail-image/

    embed.set_footer(text="V1.0.3 - Powered by Space-X API V4 - Report any bugs to Xpira#4322",
                     icon_url="https://www.google.com/url?sa=i&url=https%3A%2F%2Fcommons.wikimedia.org%2Fwiki%2FFile%3A"
                              "SpaceX-Logo-Xonly.svg&psig=AOvVaw1lPV6JaVT_WXWEsE5pvBKV&ust=1630290740950000&source=imag"
                              "es&cd=vfe&ved=0CAgQjRxqFwoTCLiHmreY1fICFQAAAAAdAAAAABAD")
    await message_channel.send("<@&822264801094926367>", embed=embed)


def checktime():
    print("TASK - COUNTDOWN STARTED")
    while True:
        response = requests.get("https://api.spacexdata.com/v4/launches/next")

        launch_date = response.json()['date_unix']
        time_left = launch_date - time.time()
        # https://stackoverflow.com/questions/45008041/writing-data-to-a-file-python
        with open("notify.log", "a") as myfile:
            myfile.write('RESPONSE: ' + str(response.status_code) + '\n')
            myfile.write('TIME LEFT: ' + str(int(time_left)) + '\n')
            myfile.write('---------- \n')
            myfile.close()

        if 1800 > int(time_left) > 0:

            with open("notify.log", "a") as myfile:
                myfile.write('ENTERING COUNTDOWN' + '\n')
                myfile.write('DATE -------------' + datetime.utcfromtimestamp(time.time()).strftime("%c") + '\n')
                myfile.write('TIME LEFT --------' + str(time_left) + '\n')
                myfile.write('---------- \n')
                myfile.close()

            # Gets data to send to discord
            client.loop.create_task(getdata())

            with open("notify.log", "a") as myfile:
                myfile.write('EXITING COUNTDOWN' + '\n')
                myfile.write('DATE -------------' + datetime.utcfromtimestamp(time.time()).strftime("%c") + '\n')
                myfile.write('---------- \n')
                myfile.close()

            # Checking for scrubbed launch

            # gets name of rocket to check and see if it matches with current name
            name = response.json()['name']
            i = 0
            while i < 20:
                response = requests.get("https://api.spacexdata.com/v4/launches/next")
                current_name = response.json()['name']
                if response.json()['success']:
                    with open("notify.log", "a") as myfile:
                        myfile.write('SUCCESSFUL' + '\n')
                        myfile.write(
                            'DATE -------------' + datetime.utcfromtimestamp(time.time()).strftime("%c") + '\n')
                        myfile.write('---------- \n')
                        myfile.close()
                    break
                elif response.json()['date_unix'] != launch_date & str(current_name) == str(name):
                    with open("notify.log", "a") as myfile:
                        myfile.write('POTENTIAL SCRUB' + '\n')
                        myfile.write(
                            'DATE -------------' + datetime.utcfromtimestamp(time.time()).strftime("%c") + '\n')
                        myfile.write('---------- \n')
                        myfile.close()
                    client.loop.create_task(scrubbed())
                time.sleep(10)
                i += 1

        # Sleep 60 seconds and request again to check for launches
        time.sleep(60)
        if response.json()['success']:
            with open("notify.log", "a") as myfile:
                myfile.write('SUCCESSFUL' + '\n')
                myfile.write(
                    'DATE -------------' + datetime.utcfromtimestamp(time.time()).strftime("%c") + '\n')
                myfile.write('---------- \n')
                myfile.close()


if __name__ == '__main__':
    t1 = threading.Thread(target=checktime).start()

client.run('')