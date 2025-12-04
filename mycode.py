import pandas as pd
import os


data={"Name":["Tom","nick","krish","jack"],
      "Age":[20,21,19,18],
      "city":["Newyork","Paris","Berlin","London"]}

df=pd.DataFrame(data)
print("Dataframe created successfully.")
#add new row to the dataframe for v2

new_row = {"Name": "Sara", "Age": 22, "city": "Tokyo"}
df = df._append(new_row, ignore_index=True)
print("New row added successfully.")

#adding new row for v3
new_row_v3 = {"Name": "Liam", "Age": 23, "city": "Sydney"}
df = df._append(new_row_v3, ignore_index=True)
print("Another new row added successfully.")  




data_dir = "data"
os.makedirs(data_dir, exist_ok=True)
file_path = os.path.join(data_dir, "mydata.csv")

df.to_csv(file_path, index=False)
print(f"CSV file saved to {file_path}")