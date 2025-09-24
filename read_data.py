import os
import ximu3csv
import matplotlib.pyplot as plt
import numpy as np

devices = ximu3csv.read(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Test"))

devices = {d.device_name: d for d in devices}

carpus = devices["Twintig Carpus"]
pads = devices["Twintig Tap Pads"]

plt.plot(carpus.inertial.timestamp, np.linalg.norm(carpus.inertial.accelerometer.xyz, axis=1))

plt.plot(pads.notification.timestamp, np.ones_like(pads.notification.timestamp), "^")

plt.show()
