import numpy as np

FILE = "Sample_ Superstore.csv"

raw = np.loadtxt(
    FILE,
    delimiter=",",
    dtype=str,
    quotechar='"',
    comments=None,
    encoding="latin-1"
)

header = [h.replace("ï»¿", "").strip() for h in raw[0]]
rows = raw[1:]

def col(name):
    return rows[:, header.index(name)]

print("Rows and columns:", rows.shape)
print(header)

sales = col("Sales").astype(float)
quantity = col("Quantity").astype(float)
discount = col("Discount").astype(float)

Order_id = col("Order ID")
customer_id = col("Customer ID")
segment = col("Segment")
region = col("Region")
category = col("Category")
sub_cat = col("Sub-Category")
ship_mode = col("Ship Mode")
state = col("State")