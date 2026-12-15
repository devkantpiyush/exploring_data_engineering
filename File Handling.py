#1#
f = open("sample.txt","w")
f.write("hello world")
f.write("\nkya ho rha hai?")
f.close()
f=open("sample.txt","a") #a stands for appens and it adds the text from the last line 
f.write("\nsab badhiya") 
f.close()
#2#we can directly use with and as to automatically close the file after each action 
with open("sample2.txt","w") as g:
    g.write("devkant mahan hai")
    g.write("\nkya ho gaya?")
#3#how to write multiple lines at one time 
lines = ["ram\n","aam\n","khata\n","hai"]
with open("sample3.txt","w") as c:
    c.writelines(lines)
#reading a text file
with open("sample.txt","r") as f:
    data = f.read()
print(data)

with open("sample.txt","r") as f:
    data = f.read()
    print(data)
#above both will give the same result as "read" read the whole file at once  
#we can readline to read each line 
print()  
with open("sample2.txt","r") as g:
    print(g.readline()) #after each print,line changes 
    print(g.readline())   
#we can also retrive the list of lines in a list,we will use readlines for this 
with open("sample3.txt","r") as h:
    lines = h.readlines() 
print(lines)        
with open("sample2.txt","r") as g:
    line_ = g.readlines()
print(line_)
#in real case scenerio a file is not read at once,it is always read in chunks for less load on memory at once 
with open("sample.txt", "r") as f:
    flag = True

    while flag == True:
        data = f.read(5)

        if data == "":
            flag = False
        else:
            print(data)
#in the above case 5 characters are loaded at a time 
# with open("sample.txt","a") as f:
#     f.write([1,2,3,4])
#the above will give the error because for normal txt file we have to use only string....so we use diff file format
# and that file format is JSON
import json 
data = [1,2,3,4,5]
with open("data.json","w") as d:
    json.dump(data,d)

import json

data = {"name": "Rahul", "age": 20}

json_string = json.dumps(data)

# Later, convert it back into a Python dictionary
original_data = json.loads(json_string)
print(json_string) #it looks same but it is now json string which is understood by many programming languages
print(type(json_string))
print(type(original_data))
print(original_data["name"]) 

import json

data = {"name": "Aarav", "skills": ["Python", "Git"], "active": True}

# Without indent (Default)
with open("compact.json", "w") as f:
    json.dump(data, f)

# With indent=4
with open("readable.json", "w") as f:
    json.dump(data, f, indent=4)

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Nitish", 33)    

def show_object(person):

    if isinstance(person, Person):
        return {
            "name": person.name,
            "age": person.age
        }

with open("person.json", "w") as f:
    json.dump(person, f,default = show_object)

#but json dont presrve the data typope of python and also not able to recognize if we form our own custom class 
#so we use a diff serialization technique known as pickling,it convert the python object into byte stream 
import pickle

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person("Nitish", 33)

with open("person.pkl", "wb") as f:
    pickle.dump(person, f)

#unpickling 
with open("person.pkl", "rb") as f:
    data = pickle.load(f)

print(data.name)
print(data.age)  

#CSV File handling 
import pandas as pd
df = pd.read_csv("students_data.csv")
print(df) 
print(df.shape)
print(df.describe())
print(df[["name", "marks"]])
# • Attributes (No brackets): These describe what an object is or store static information about it. 
# Because the DataFrame already knows its own row and column count, you just look up that value directly.
# • Examples: df.shape, df.columns, df.dtypes, df.index
# • Methods (Use brackets ()): These are functions attached to the object that perform an action or calculation. 
# The brackets tell Python to run the code and let you pass in extra arguments (options) to customize the action.
# • Examples: df.head(5), df.describe(), df.dropna(), df.read_csv()




            

        