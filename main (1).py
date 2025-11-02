# Import libraries
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv("gt_full.csv")  #set variable data to read csv file

#print legend
print("Column name descriptions:")
print("""""
Variable (Abbr.) Unit Min Max Mean

Ambient temperature (AT) C â€“6.23 37.10 17.71

Ambient pressure (AP) mbar 985.85 1036.56 1013.07

Ambient humidity (AH) (%) 24.08 100.20 77.87

Air filter difference pressure (AFDP) mbar 2.09 7.61 3.93

Gas turbine exhaust pressure (GTEP) mbar 17.70 40.72 25.56

Turbine inlet temperature (TIT) C 1000.85 1100.89 1081.43

Turbine after temperature (TAT) C 511.04 550.61 546.16

Compressor discharge pressure (CDP) mbar 9.85 15.16 12.06

Turbine energy yield (TEY) MWH 100.02 179.50 133.51

Carbon monoxide (CO) mg/m3 0.00 44.10 2.37

Nitrogen oxides (NOx) mg/m3 25.90 119.91 65.29


data.head:""")
print(data.head())

#Remove Collumns
data.drop(
    columns=["AFDP", "CDP"], inplace=True
)  #drop (remove) columns, inplace=True means that the changes will be made in the original dataframe

#ax = data.plot, ax is the actual graph not including the title, labels, etc.
ax = data.plot(x="TIT",
               y="TAT",
               kind="hist",
               color="royalblue",
               alpha=0.6,
               figsize=(6, 4))  #Graph 1 ^
ax = data.plot(
    x="TIT",  #X axis (-)
    y="TAT",  #Y axis (|)
    kind="scatter",  #kind="scatter" -> scatter plot
    s=5,  #s -> size of the dots
    color="royalblue",  #color of the graph
    alpha=0.6,  #transparency
    figsize=(6, 4)  #figsize -> size of the graph
)  #Graph 2 ^
ax = data.plot(x="CO",
               y="NOX",
               kind="hist",
               color="royalblue",
               alpha=0.6,
               figsize=(6, 4))  #Graph 3 ^
ax = data.plot(x="CO",
               y="NOX",
               kind="scatter",
               s=5,
               color="royalblue",
               alpha=0.6,
               figsize=(6, 4))  #Graph 4 ^
plt.show()  #Shows the graph, plt is the library for the graph (matplotlib), show() is the function to show the graph