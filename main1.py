import random
import time

def getrandomdate(startdate,endate):
    randomgenerator = random.random()
    dateformat = "%m/%d/%Y"
    startime = time.mktime(time.strptime(startdate,dateformat))
    endtime = time.mktime(time.strptime(endate,dateformat))
    randomtime = startime+randomgenerator*(endtime-startime)
    randomdate = time.strftime(dateformat,time.localtime(randomtime))
    return randomdate
print(getrandomdate("1/5/2014","1/5/2026"))