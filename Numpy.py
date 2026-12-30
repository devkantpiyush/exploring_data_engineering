import numpy as np
print(np.arange(10,41,2))
print(np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
]))
# Print:
# 1. Its ndim.
# 2. Its shape.
# 3. Its size.
# 4. Its dtype.
# 5. Its itemsize.
cars = np.array([
    [1200, 15.5, 4],
    [1500, 18.2, 4],
    [1800, 12.8, 6],
    [2000, 14.5, 6],
    [1250, 12.5, 5]
])
print(cars.ndim)
print(cars.shape)
print(cars.size)
print(cars.dtype)
print(cars.itemsize)
new_cars = cars.astype(np.float32) #we cant direcly use float32 cause it is not built in python data data type
print(new_cars)
print(new_cars.dtype)
print(new_cars.itemsize) #half reduction in itemsize in comp with float64 

# 1. Extract the mileage column of all five cars.
# 2. Extract the complete records of cars weighing more than 1500.
# 3. Extract cars that have 4 cylinders and mileage greater than 15.
# 4. Select the first and last car records using fancy indexing.
print(cars[:,1])
print(cars[cars[:,0]>1500])
print(cars[(cars[:,2]==4) & (cars[:,1]>15)]) 
print(cars[[0,3]])
# 1. Increase the mileage of every car by 10%.
# 2. Calculate the weight of each car in kilograms if the given weight is in pounds. Use the conversion factor 0.453592.
# 3. Find cars whose mileage is between 13 and 17 (both conditions must hold).
mileage = cars[:,1]   
new_mileage = mileage + mileage*0.1 
print(new_mileage)
weight = cars[:,0] 
new_weight = weight*0.453592
print("weight of the cars in kg kg is:",new_weight)
req = cars[(cars[:,1]>=13) & (cars[:,1]<=17)]    
print(req) 
print(np.sum(cars, axis=0))
print(np.sum(cars, axis=0, keepdims=True)) #keepdims helps to maintain the dimension of the dataset 

# Use the cars array.

# Q1. Find the average mileage of all cars.

# Q2. Find the maximum and minimum weight.

# Q3. Calculate the average of each column using axis.

# Q4. What is the difference between these two operations?

avg_mileage = np.mean(cars[:,1])
print(avg_mileage)

max_weight = np.max(cars[:,0]) 
print(max_weight)

min_weight = np.min(cars[:,0])
print(min_weight)

avg_column = np.mean(cars,axis=0,keepdims=True) #it will retain the dimension of the dataset 
print(avg_column) 

avg_column_ = np.mean(cars,axis=0) #it will change it to 1D array 
print(avg_column_) 

#flatten vs Ravel :- both convert the N dimensional array into the 1 dimensional 
arr = np.array([1,2,3,4,5]) 
flat = arr.flatten() 
print(flat)
flat[0] = 99 
print(arr)
print(flat) 

arr_ = np.array([4,9,1,5,7,8])
rav = arr_.ravel()
rav[0] = 69 
print(arr_)   
#so we can see that the flatten creates a separate copy of the array whereas the ravel modify the original array   

a = np.array([10, 20, 30, 40])

b = a[1:3].copy()
b[0] = 999

print(a)
print(b)  
print(np.random.rand(5)) 
print(np.random.randint(1, 10, size=5)) 
print(np.random.randn(5)) 
value = np.random.randn(5)
print(np.mean(value))   #it is close to 0 
print(np.std(value))  #close to 1  
np.random.seed(69)

print(np.random.randint(1, 10, size=5))   

arr = np.array([10, 20, 30, 40])

np.save("mydata.npy", arr) 