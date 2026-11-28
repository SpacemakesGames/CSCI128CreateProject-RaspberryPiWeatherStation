# Josh Nageli
# CSCI 128 Section: A
# Raspberry PI Weather Station W/ Discord Integration


#Imports
import discord
import time

#Discord setup
intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

altitudeM = 1930.298

forecasts = [
    "",
    "Settled Fine",
    "Fine Weather",
    "Fine Becoming Less Settled",
    "Fairly Fine Showery Later",
    "Showery Becoming more unsettled",
    "Unsettled, Rain later",
    "Rain at times, worse later",
    "Rain at times, becoming very unsettled",
    "Very Unsettled, Rain",
    "Stormy, Much Rain",
    "Settled Fine",
    "Fine Weather",
    "Fine, Possibly showers",
    "Fairly Fine, Showers likely",
    "Showery Bright Intervals",
    "Changeable some rain",
    "Unsettled, rain at times",
    "Rain at Frequent Intervals",
    "Very Unsettled, Rain",
    "Settled Fine",
    "Fine Weather",
    "Becoming Fine",
    "Fairly Fine, Improving",
    "Fairly Fine, Possibly showers, early",
    "Showery Early, Improving",
    "Changeable Mending",
    "Rather Unsettled Clearing Later",
    "Unsettled, Probably Improving",
    "Unsettled, short fine intervals",
    "Very unsettled, Finer at times",
    "Stormy, possibly improving",
    "Stormy, much rain"
]


def discordBot(apikey, altitude):
    weatherData = {}

    @client.event
    async def on_ready():
        print(f"We have logged in as {client.user}")
        
       
    
    @client.event
    async def on_message(message):
        
        if message.author == client.user:
            return

        if message.content.lower().startswith("hey skyeye"):
            await message.channel.send("Online and reporting for duty!")

        if message.content.lower().startswith("skyeye how you feeling"):
            await message.channel.send("My status? Well I'm feeling a little excited!")
        

        if message.content.lower().startswith("Thanks skyeye"):
            await message.channel.send("aw thanks boss!")
            
        if message.content.lower().startswith("skyeye run tests"):
            await message.channel.send("Aye Aye boss! What test case should we use rn? Settled Fine or Rainy?")


        if message.content.lower().startswith("settled fine"):
            filename = "datareadingsCase1.txt"
            weatherData.clear()
            getData(weatherData, filename)
            await message.channel.send("Got it! Running Settled Fine Case")
        elif message.content.lower().startswith("rainy"):
            filename = "datareadingsCase2.txt"
            getData(weatherData, filename)
            await message.channel.send("Got it! Running Rainy Case")


            

        
        if message.content.lower().startswith("skyeye get the latest weather"):
            mostRecentTime = next(reversed(weatherData), None)
            await message.channel.send(f"Its currently {mostRecentTime}, the temperature is {weatherData[mostRecentTime]["tempC"]} C, and the pressure is {weatherData[mostRecentTime]["pressure"]} Hpa")

        if message.content.lower().startswith("skyeye can you run a check on the weather?"):
            await message.channel.send("Alrighty! Running calculations now!")

            time, forecast = zambretti(weatherData, altitude)
            await message.channel.send(f"Done!!! At {time} we're currently looking at a forecast of {forecast}")




    client.run(key)

def calcSeaLevel(pressure, temp, altitude):
    tempK = temp + 273.15
    return pressure * (1 - (0.0065 * altitude) / (tempK + 0.0065 * altitude)) ** (-5.257)

def zambretti(weatherData, altitude):
    times = list(weatherData.keys())

    for time in range(3, len(times)):
        currentTime = times[time]
        past3Hour = times[time - 3]

        current = weatherData[currentTime]
        data3Hour = weatherData[past3Hour]

        currentP = calcSeaLevel(current["pressure"], current["tempC"], altitude)
        pastP = calcSeaLevel(data3Hour["pressure"], data3Hour["tempC"], altitude)

        diff = currentP - pastP

        if diff <= -1.6:
            trend = "Falling"
            z = round(127 - (currentP * 0.12))
            index = max(1, min(9, z))
        elif diff >= 1.6:
            trend = "Rising"
            z = round(185 - (0.16 * currentP))
            index = max(20, min(32, z))
        else:
            trend = "Steady"
            z = round(144 - (0.13 * currentP))
            index = max(10, min(19, z))

        forecast = forecasts[index]
    return currentTime, forecast

def getData(weatherData, filename):
    with open(filename, "r") as file:
        content = file.read()

    raw_data = content.split("}")

    for data in raw_data:
        if "{" not in data:
            continue
        cleanData = data.split("{", 1)[1].strip()

        entry = {}
        pairs = cleanData.split(",")

        for pair in pairs:
            if ":" not in pair:
                continue

            key, value = pair.split(":", 1)

            key = key.strip().strip('"')
            value = value.strip().strip('"')

            if key == "pressure":
                value = float(value)
            elif key == "tempC":
                value = int(value)
            
            entry[key] = value
        
        time_data = entry.pop("time")
        weatherData[time_data] = entry
    return weatherData


if __name__ == "__main__":
    key = ""
    with open("apikey.env", "r") as file:
        apikey = file.read()
    key = apikey
   # data = getData(weatherData)
    discordBot(key, altitudeM)

            

    

    

   




