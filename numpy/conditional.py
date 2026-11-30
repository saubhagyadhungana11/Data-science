import numpy as np

marks = np.array([35, 80, 45, 90, 25, 70])

# Replace marks below 40 with 40.
# Replace marks above 80 with 80.
# Use np.where().

ans = np.where(marks<40,40,np.where(marks>80,80,marks))
print(ans)







