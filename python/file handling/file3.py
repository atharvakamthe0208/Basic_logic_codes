import csv
# with open('demo.csv','w',newline='')as f:
#     write=csv.writer(f)
#     write.writerow(['id','name','age'])
#     write.writerows([[1,'ram',20],[2,'om',80]])

with open('demo.csv','r+',newline='')as f:
    data=csv.DictReader(f)
    print(data)
    
    for i in data:
        #print(i.get('id'),i['name'])
        if i['name']=='ram':
            i['name']='ramesh'
            print(i['id'],i['name'],i['age'])


