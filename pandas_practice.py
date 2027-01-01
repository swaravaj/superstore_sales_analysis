import pandas as pd
import numpy as np

# Employees
emp = pd.DataFrame({
    "emp_id": [101,102,103,104,105,106,107,108],
    "name": ["Asha","Ravi","Meena","John","Sara","Imran","Priya","Karan"],
    "dept_id": [1,2,1,3,2,3,1,5],
    "city": ["Mumbai","Pune","Mumbai","Delhi","Pune","Delhi","Chennai","Mumbai"],
    "salary": [50000,62000,58000,45000,70000,52000,65000,48000],
    "age": [25,32,29,41,35,27,38,23]
})

# Departments (dept 4 has no employees; dept 5 is not listed)
dept = pd.DataFrame({"dept_id": [1,2,3,4], "dept_name": ["IT","Finance","HR","Marketing"]})

# Sales
sales = pd.DataFrame({
    "month": ["Jan","Jan","Jan","Jan","Feb","Feb","Feb","Feb"],
    "region": ["North","North","South","South","North","North","South","South"],
    "product": ["Laptop","Mobile","Laptop","Mobile","Laptop","Mobile","Laptop","Mobile"],
    "units": [10,25,8,30,12,20,15,28],
    "revenue": [500,375,400,450,600,300,750,420]
})

# Data with missing values
marks = pd.DataFrame({
    "student": ["A","B","C","D","E","F"],
    "section": ["X","X","X","Y","Y","Y"],
    "maths": [80,np.nan,70,90,np.nan,60],
    "science": [75,85,np.nan,np.nan,65,70],
    "grade": ["A","B",None,"A",None,"C"]
})

# Data with duplicates
orders = pd.DataFrame({
    "order_id": [1,2,2,3,4,4,5],
    "customer": ["Amit","Bina","Bina","Amit","Chetan","Chetan","Bina"],
    "item": ["Pen","Book","Book","Bag","Pen","Pencil","Pen"],
    "amount": [10,200,200,500,10,5,10]
}) 
print("\nEMPLOYEES:")
print(emp)

print("\nDEPARTMENTS:")
print(dept)

print("\nSALES:")
print(sales)

print("\nMARKS:")
print(marks)

print("\nORDERS:")
print(orders)

pd.DataFrame([10,20,30,40],columns=['score'])

pd.DataFrame([['Tom',20],['Nina',22],['Ali',21]], columns=['name','age']) 

pd.DataFrame([('pen',10),('book',120),('bag',700)], columns=['product','price'], index=['p1','p2','p3'])

names=['A','B','C']
marks_list=[88,92,79]
pd.DataFrame(list(zip(names,marks_list)), columns=['names','marks'])

pd.DataFrame([{'a':1,'b':2},{'a':3}])

pd.DataFrame({'name':['A','B','C'],'marks':[80,90,70]})

pd.DataFrame({'name':['A','B','C'],'marks':[80,90,70]}, index = ['s1','s2','s3'])

pd.DataFrame({'x':pd.Series([1,2],index=['a','b']), 'y':pd.Series([3,4], index=['b','c'])}) 

pd.DataFrame.from_dict({'r1':[1,2],'r2':[3,4]}, orient='index', columns=['A','B'])

emp.head(2)

emp.tail(3)

emp.describe()

retail_df = pd.read_csv("Sample_ Superstore.csv")

retail_df.head(3)

retail_df.columns

retail_df.shape

retail_df['Category'].unique()

retail_df['Category'].nunique()

pd.merge(emp,dept, on='dept_id', how='inner') 

pd.merge(emp, dept, on='dept_id', how='left')

pd.merge(emp, dept, on='dept_id', how='right') 

m = pd.merge(emp , dept, on = 'dept_id', how='left', indicator = True)
m[m['_merge']=='left_only']

marks['science'].fillna(marks['science'].mean())


retail_df['Category'].unique()

retail_df['Category'].nunique()

pd.DataFrame({'name':['A','B','C'],'marks':[80,90,70]}, index = ['s1','s2','s3'])

pd.DataFrame({'x':pd.Series([1,2],index=['a','b']), 'y':pd.Series([3,4], index=['b','c'])}) 

pd.merge(emp,dept, on='dept_id', how='inner') 

pd.merge(emp, dept, on='dept_id', how='left')

pd.merge(emp, dept, on='dept_id', how='right') 

m = pd.merge(emp , dept, on = 'dept_id', how='left', indicator = True)

emp.head(2)

emp.tail(3)

emp.describe()

print("\nDEPARTMENTS:")
print(dept)

retail_df.head(3)

retail_df.columns

retail_df.shape


m = pd.merge(emp , dept, on = 'dept_id', how='left', indicator = True)

pd.DataFrame({'x':pd.Series([1,2],index=['a','b']), 'y':pd.Series([3,4], index=['b','c'])}) 

pd.merge(emp,dept, on='dept_id', how='inner') 

pd.merge(emp, dept, on='dept_id', how='left')

