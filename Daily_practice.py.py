# n=5
# mid=(n+1)//2
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j<=i:

#          if i==1 or i==n or j==1 or j==n or i==mid or j==mid or i==j or j<=i:
#             print("*",end=" ")
#         else:

#             print(" ",end=" ")
            
#     print() 








# n=int(input("enter the size"))
# for row in range(n):
#     for col in range(n):
#         print("*",end=" ")
#     print()

# #left side traingle
# n=int(input())
# for row in range(n):
#     for col in range(row+1):
#         print("*",end=" ")
#     print()

# right side triangle
#n=int(input())
#for row in range(n):
#    for col in range(n-row):
#        print("*",end=" ")
#    print()

# right side triangle
# n=int(input())
# for row in range(n):
#     for spaces in range(n-row-1):
#         print(" ",end=" ")
#     for col in range(row+1):
#         print("*",end=" ")
#     print()

# n=int(input())
# mid=n//2
# for i in range(n):
#     for j in range(n):
#         if i==0 or j==0 or (i==(n-1) and j<=mid) or (j==mid and i>=mid) or (i==mid and j>=mid) or (j==(n-1) and i==mid) :
#             print("*",end=" ")
#         else:
#             print(" ", end= " ")
#     print()
   

#                             ________functions___________________________________________________

# def check(s):
#     vc=cc=dc=sc=0
#     wc=1
#     vol="aeiouAEIOU"
#     for i in s:
#         if i.isalpha():
#             if i in vol:
#                 vc+=1
#             else:
#                 cc+=1
#         elif i.isdigit():
#             dc+=1
#         elif i.isspace():
#             wc+=1
#         else:
#             sc+=1
#     print(f"vol count :{vc}")
#     print(f"con count :{cc}")
#     print(f"dig count :{dc}")
#     print(f"word count :{wc}")
# check("python programming lang : version 3.141")



# def display ():
#     global num
#     num+="akhil"
#     print("inside num ",num)
# num="code"
# display()
# print("outside num:",num)


# def courses():
#     course="java"
#     print("in the start :",course)
#     def change():
#         nonlocal course
#         course = "python"
#         print("changed",course)
#         change()
#         print("final:",course)
# courses ()

# s="python"
# len=5
# print(len)


# def display(s,ind):
#     if ind==len(s):
#         return
#     print(s[ind])
#     display(s,ind+1)
# s="python"
# display(s,0)

# def display(s,ind):
#     if ind==len(s)+1:
#         return
#     print(s[:ind])
    
#     display(s,ind+1)
    
    
# s="python"
# display(s,0)


# n=int(input())
# c=1
# for i in range(n):
#     for j in range(i+1):
#         print(c,end=" ")
#         c+=1
#     print()

# n=int(input())
# c=1
# for i in range(n):
#     for j in range(i+1):
#         print(i*j,end=" ")
        
#     print()
    
# n=int(input("enter the num:"))
# for i in range(n):


#     for j in range(i+1):
#         print(chr(65+j),end="")
#     print()

# l=[120,220,36,58,845,87,12,69]
# i=0
# m=0
# while i<len(l):
#     if l[i]>m:
#         m=l[i]
# print(m)
   
                                            #    list comprehension   ***********************************************************************
# l=[1,2,3,4,5,6,7]
# res=[i*l[i] for i in range(len(l))]
# print(res)

# l=[1,2,3,4,5,6,7]
# res=[i for i in l if i%2==0]
# print(res) 


                                        #    lamda functions#################################################################################
# l="python programming"
# l=["operators","control","conditional","oops","files","exceptional"]
# res = list(filter(lambda i: i[0]  not in "aeiouAEIOU",l))
# print(res)



# data={
#     'dell':{'stock':0,'price':89000},
#     'lenova':{'stock':15,'price':55000},
#     'mac':{'stock':8,'price':120000},
#     'hp':{'stock':12,'price':45000},
#     'thinkpad':{'stock':0,'price':37000}
# }
# res = list(filter(lambda i: data[i] ['price'] >=50000,data))
# print(res)




# data={
#     'dell':{'stock':0,'price':89000},
#     'lenova':{'stock':15,'price':55000},
#     'mac':{'stock':8,'price':120000},
#     'hp':{'stock':12,'price':45000},
#     'thinkpad':{'stock':0,'price':37000}
# }
# res={i:data[i]['price'] for i in data}
# L2H=dict(sorted(res.items(), key=lambda i:i[1]))
# H2L=dict(sorted(res.items(), key=lambda i:i[1],reverse=True))
# print("low to high:")
# print(L2H)
# print("high to low")
# print(H2L)



# from functools import reduce
# l=[1,2,2,3,4,5,5,6,12,,234,5,2445,2334,531]
# m=["operators","control","conditional","oops","files","exceptional"]
# ms= reduce(lambda sum, i:sum+","+i,m)
# s= reduce(lambda sum, i:sum+","+i,m)
# p= reduce(lambda sum, i:sum+","+i,m)

# print(s,p,ms)
           

# def reels():
#     r=["1.....100","101....200","201.....300","301....400","401.....500","501...600"]
#     for i in  r :
#         yield i
# scroll=reels()
# print(next(scroll))
# print(next(scroll))
# print(next(scroll))
# print(next(scroll))
# print(next(scroll))
# print(next(scroll))

                                            #  modules     ___________________________________________________________________
# from datetime import date,time,datetime
# t= date.today()
# print(t)
# print(t.year)
# print(t.month)
# print(t.day)
# print(t.weekday())


# from datetime import date,time,datetime,timedelta
# n=datetime.now()
# print(n.strftime("%Y/%m/%d"))
# print(n.strftime("%Y/%m/%d"))
# print(n.strftime("%y/%m/%d %H %M %S"))
# print(n.strftime("%y/%m/%d %H %M %S %p"))
# print(n.strftime("%y/%m/%d %H %M %S %p"))


from datetime import date,time,datetime,timedelta
n=datetime.now()
d=date.today()
a7=d-timedelta(days=20)
a15=n+timedelta(minutes=15)
print(a15)
