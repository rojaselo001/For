import time

# - - - Row 0
# - - - Row 1
# - - - Row 2

start_time = time.time()
for row in range(3):
    for col in range(3):
        print("-", end=" ")
    print()

end_time = time.time()

execution_time = end_time - start_time
print(f"Time Elapsed: {execution_time} seconds")
#for row in range(3):
    #for col in range(3):
    #print()
# Row 0
#for col in range(3):
    #print("-",end = " ")

#print()

# Row 1
#for col in range(3):
    #print("-", end = " ")

#print()

# Row 2
#for col in range(3):
    #print("-", end = " ")

#print()