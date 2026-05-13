import pytz
from datetime import datetime

(city1)=input('enter 2 city')

city1 = pytz.utc
city2 = pytz.utc
now_utc = datetime.now(city1)
print(now_utc)
(city2)=input('enter 2 city')





now_utc = datetime.now(city2)
print(now_utc)