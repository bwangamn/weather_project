def get_weather(city):
    data={
        "Lusaka":{"temp":22,"desc":"sunny"},
        "London":{"temp":-4,"desc":"chilly"},
        "New York":{"temp":15,"desc":"rainy"} 
    }
    #list of data
    #If the city isn't found, return a dictionary that still has "temp" and "desc"
    info =data.get(city,{"temp":"N/A","desc":"unknown city"})
    #dictionary reconstruction
    return {"city":city,"temp": info["temp"],"desc": info["desc"]}
