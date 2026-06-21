from datetime import datetime
import pytz
ist=pytz.timezone("Asia/Kolkata")
timestamp = datetime.now(ist).hour
if (0<=timestamp<12):
    print("Good morning!")
elif (17>timestamp):
    print("Good afternoon!")
elif (21>timestamp):
    print("Good evening!")
else:
    print("Good night!")
