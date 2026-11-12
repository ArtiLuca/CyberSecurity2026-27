#!/usr/bin/env python3
import random
import sys
import time

cur_time = str(time.time()).encode('ASCII')
random.seed(cur_time)

msg = input('Your message: ').encode('ASCII')
key = [random.randrange(256) for _ in msg]
c = [m ^ k for (m,k ) in zip(msg + cur_time, key + [0x88]*len(cur_time))]

print(f"Current Time: {cur_time} of length = {len(cur_time)}")
print(f"Message: {msg} of length = {len{msg}}")
print(f"Length = {len(msg)}")
print(f"Key: {key} of length = {len(key)}")
print(f"c: {c} of length = {len(c)}")


# with open(sys.argv[1], "wb") as f:
#    f.write(bytes(c))
