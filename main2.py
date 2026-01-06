def hotelcost(nights):
    return 140*nights
def planecost(city):
    if "choarlotte"==city:
        return 183
    elif"tanpa"==city:
        return 220
    elif"pittsburgh"==city:
        return 222
    elif"tanpa"==city:
        return 220
    elif"los angles"==city:
        return 475

def carcost(days):
    if days>=7:
        return 40*days-50
    else:
        return 40*days 
    
print("cost of car rentel ",carcost(8))
print("hotelcost ", hotelcost(7))
print("planecost",planecost("tanpa"))
    
