# Numerical Python and Matplotlib
from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
   document.getElementById('output').innerHTML = " "


   albums = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
   sold_albums = np.array([4, 2, 3, 4, 7, 3, 1])
   sample_graph = plt.plot(albums, sold_albums)
   plt.show(sample_graph)

   plt.title("Albums Sold")  
   # adding the graph title
   plt.xlabel("Days")  
   # adding the x label
   plt.ylabel("Number of Albums")  
   # adding the y label