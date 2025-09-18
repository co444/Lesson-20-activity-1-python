from datetime import date,datetime,time
import calendar
i = datetime.now()
print(i)
i2 = date.today()
print(f"This is today's date {i2}")
i3 = i2.month
i4 = i2.day
i5 = i2.year
print(f"{i3}-{i4}-{i5}")
yy = 2028
mm = 2
print(calendar.month(yy,mm))