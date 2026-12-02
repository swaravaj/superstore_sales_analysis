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

print("Q1:", np.sum(sales)) #total sales

print("Q2:", np.mean(sales))

print("Q3:", np.median(sales))

print("Q4:", np.min(sales), np.max(sales))

print("Q5:", np.ptp(sales)) 

q1, q2, q3 = np.percentile(sales, [25, 50, 75]) #frequency of highest values
print("q11:", q1, q2, q3)

iqr = q3 - q1
print("q12", iqr)

lower, upper = q1 - 1.5*iqr , q3 + 1.5*iqr
outlier = (sales<lower) | (sales>upper)
print ("q14:", np.count_nonzero(outlier))

print("q15:", sales[outlier].sum() / sales.sum()*100)

print("q16:", sales.mean(), sales[~outlier].mean())

for c in np.unique (category):
  x = sales[category == c]
  print ("q27:", c, x.sum(), x.mean(), np.median(x))  # total mean, median, sum for each category

  regions, idx = np.unique(region, return_inverse=True)
region_total = np.bincount(idx, weights=sales)
print("q28:", regions[np.argmax(region_total)], region_total.max())

