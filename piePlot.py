import matplotlib.pyplot as plt

# Declaration
x = [10,20,30,40,50]
y = ["Apple","Orange","Chickoo","Banana","Pineapple"]

# Plot
plt.pie(x, labels=y,
        autopct="%1.1f%%",
        explode=[0,0.1,0,0.1,0],
        shadow=True,
        startangle=0,
        colors=("red","green","blue","cyan", "magenta"),
        textprops=dict(fontsize=10, fontweight="bold"),
        labeldistance=1.1,
        counterclock=False,
        wedgeprops=dict(linestyle="-", linewidth=0.5, edgecolor="black"),
        rotatelabels=True,
        radius= 1.5
        )
plt.title("Fruit Pie Chart", fontsize=12, fontweight="bold", color="blue")
plt.autoscale(tight=True)
plt.legend(loc="upper center", bbox_to_anchor=(0.5, -0.05), fontsize=10, facecolor="lightgrey", edgecolor="black")
plt.show()