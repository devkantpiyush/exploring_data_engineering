#open source data analysis and manipulation tool 
#PANDAS SERIES
import pandas as pd 
import numpy as np
#forming series from list 
runs=[1,45,6,7,8,9]
print(pd.Series(runs))
#making pandas series out of CSV tables #we will use bollywood_.csv folder for this 
try1 = pd.read_csv("Pandas/campusx_sub.csv")
print(try1)
print(type(try1))  #so bydefault it is present in pandas dataframe now we have to convert this into pandas series 
try2 = pd.read_csv("Pandas/campusx_sub.csv").squeeze("columns")
print(try2)
print(type(try2))   
#index and value 
marks = pd.Series(
    [67, 57, 89, 100],
    index=["Maths", "English", "Science", "Hindi"]
)

print(marks.index)
print(marks.values)
print(marks)  
vk = pd.read_csv("Pandas/kohli_ipl.csv",index_col="match_no").squeeze("columns")
print(vk)  

#Series Methods 
movies = pd.read_csv("Pandas/bollywood_.csv", index_col="movie").squeeze("columns")
print(movies) 
print(movies.value_counts())
#sorting the values 
print(vk.sort_values(ascending=False))
#how to get the max value by sorting 
print(vk.sort_values(ascending=False).head(1).values[0]) 
#we can also make the permanent changes in the series using inplace   
print(movies.sort_index(ascending=False,inplace=True))
print(movies) #sorted acc to index and permanent chnages 
print(vk.describe())  # the % are the percentiles 
print(vk[5:16])
vk[1]=69
print(vk) 
try2[2] = 89
print(try2)    

#its better to use loc and iloc 
import pandas as pd

s = pd.Series([100, 200, 300, 400], index=[10, 20, 30, 40])
# Position:  0    1    2    3
# Label:    10   20   30   40
# Value:   100  200  300  400
print(s.loc[10:30])
print(s.iloc[0:3]) 

#membership operator also works 
print("Evening Shadows"in movies.index) 
#by deafult it is for index 
print("Meghan Jadhav"in movies.values) 
#looping is also possible 
# for i in movies.index:
#     print(i) 

#BOOLEAN INDEXING ON SERIES 
#find the no. of 50 and 100 scored by virat kohli 
print(vk[(vk==50) | (vk==100)].size) # | give this symobol by pressing shift and \
#find the number of actors who have done more than 20 movies 
#this time we just caant say value>20 since it is not present in value for actors 
#so we have to fetech the freq of each actor we can do it by using value_counts 
#we have to store into some other variable 
num_movies = movies.value_counts() 
print(num_movies) 
print(num_movies[num_movies > 20].size) #total 7 actors 
import matplotlib.pyplot as plt

# ... your existing code ...

vk.plot()
plt.show()  # This opens the graph window on screen

#plot pie chart graph of top 20 actors 
movies.value_counts().head(20).plot(kind="pie")
plt.show()



      












