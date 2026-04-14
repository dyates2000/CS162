#got it, Danile
import matplotlib.pyplot as plot

# numbers for each group
numlist = [8, 6, 5, 3]

# matching names (same positions as numbers)
namelist = ['freshmen', 'sophomores', 'juniors', 'seniors']

# matching colors (same positions again)
colorlist = ['red', 'green', 'pink', 'yellow']

# explode only the freshmen slice
explodelist = [0.1, 0.0, 0.0, 0.0]

# make the pie chart
plot.pie(
    numlist,                 # sizes
    labels=namelist,         # names
    colors=colorlist,        # colors
    explode=explodelist,     # which slices stick out
    startangle=180,          # rotate the pie
    autopct='%.1f%%'         # show percent with 1 decimal place
)

plot.axis('equal')           # draw a circle, not an oval
plot.savefig('piechart.png') # save the picture
plot.show()                  # show it on the screen
