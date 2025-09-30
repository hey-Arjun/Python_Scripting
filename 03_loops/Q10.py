#  Impement an exponential backoff stratergy that doubles the wait time between retries , starting from 1 second but stops after  5retries
import time
wait_time = 1
max_retries = 4
attempts = 0

while attempts < max_retries:
    print("Attempt: ", attempts+1 , "- wait time" , wait_time , "seconds")
    time.sleep(wait_time)
    wait_time *= 2
    attempts += 1