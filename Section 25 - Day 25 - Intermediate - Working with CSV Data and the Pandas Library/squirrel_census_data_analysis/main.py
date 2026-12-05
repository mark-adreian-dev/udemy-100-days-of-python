import pandas

def get_color_count(color, data): 
    count = 0
    for instance in data:
        if instance == color:
            count += 1

    return count

squirrel_data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
color_data = list(squirrel_data["Primary Fur Color"].dropna().unique())
colors_instances = list(squirrel_data["Primary Fur Color"].dropna())
color_statistic = {
    "Fur Color": color_data,
    "Count": [get_color_count(color=color, data=colors_instances) for color in color_data]
}


df = pandas.DataFrame(color_statistic)
df.to_csv("squirrel_color_count_statistic.csv")