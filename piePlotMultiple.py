import matplotlib.pyplot as plt

# Declaration
x = [10,20,30,40,50]
x1 = [10,8,6,4,2]
y = ["Apple","Orange","Chickoo","Banana","Pineapple"]

# Plot Pie

plt.pie(x, labels=y,
        radius= 1.5,
        colors = ("darkred","darkgreen","darkblue","darkcyan")
        )

plt.pie(x1, radius = 0.5,
        labels = y,
        colors = ("red","green","blue","cyan"))
plt.title("Fruit Pie Chart", fontsize=12, fontweight="bold", color="blue")
plt.show()


# Plot Donut

plt.pie(x, labels=y,
        radius= 1.5,
        colors = ("darkred","darkgreen","darkblue","darkcyan")
        )

plt.pie([1], colors = ("white"), radius = 0.5)
plt.show()