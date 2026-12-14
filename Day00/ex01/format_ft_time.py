import time
import datetime

pass_time = time.time()
print("Second since January 1, 1970:", pass_time, "or", f"{pass_time:.9e} in scientific notation")
print(datetime.date.today().strftime("%b %d %Y"))
