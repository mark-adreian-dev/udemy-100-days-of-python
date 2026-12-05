# with open("./weather_data.csv") as file:
#     contents = file.readlines()
#     print(contents)

# import csv

# with open("./weather_data.csv") as file:
#     data = csv.reader(file)
#     temperature = []
#     for row in data:
#         if row[1] == "temp":
#             pass
#         else: 
#             temperature.append(int(row[1]))

#     print(temperature)

import pandas

# data = pandas.read_csv("./weather_data.csv")
# dict_data = data.to_dict()


# max_temp = data["temp"].max()
# max_tem_row = data[data.temp == max_temp]

# monday = data[data.day == "Monday"]
# monday_fareignheit = monday.temp[0] * (9/5) + 32


data_dict = {
    "students": ["Amy", "James", "Angela"],
    "scores": [76, 56, 65]
}

# df = pandas.DataFrame(data_dict)
# df.to_csv("new_csv_file.csv")

data = pandas.read_csv("new_csv_file.csv")
print(data)