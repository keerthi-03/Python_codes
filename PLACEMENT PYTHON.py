#!/usr/bin/env python
# coding: utf-8

# In[1]:


a = int(input("enter the number: "))
b = int(input("enter the number: "))
print(a+b)
print(a-b)
print(a/b)
print(a*b)
print(a//b)


# In[2]:


a = int(input("enter the number: "))
b = int(input("enter the number: "))
c = a+b
d = b-a
e = a*b
f = b/a
print(c,d,e,f)


# In[3]:


a = int(input("enter the number: "))
b = int(input("enter the number: "))
a+b


# In[4]:


print(12)
print(11)


# In[5]:


print(12)

print(11)


# In[6]:


for i in range(5):
    print(" * " * 5)


# In[7]:


for i in range(5):
    print("*")


# In[8]:


for i in range(5):
    print("*" * 5)


# In[9]:


for i in range(1,5):
    print("*" *i)


# In[10]:


for i in range(1,5):
    print("* " *i)


# In[11]:


for i in range(5):
    print("* " *i)


# In[12]:


for i in range(5,0,-1):
    print("*" *i)


# In[13]:


for i in range(4,0,-1):
    print("*" *i)


# In[14]:


n=5
for i in range(n):
    for j in range(n - i - 1):
        print(" ",end=" ")
    for k in range(2 * i + 1):
        print("*" , end=" ")
    print()


# In[15]:


n= 5
for i in range(1,n):
    print(" ",(n-i),'* ' *i)


# In[16]:


a = input("enter the input: ")
if a==a[::-1]:
    print("palindrome")
else:
    print("not a palindrome")


# In[17]:


a = input("enter the input: ")
if a==a[::-1]:
    print("palindrome")
else:
    print("not a palindrome")


# In[18]:


a = input("enter the input: ")
if a==a[::-1]:
    print("palindrome")
else:
    print("not a palindrome")


# In[19]:


word = "C++"
word = word[:1] + 'P' + word[2:]
print(word)


# In[20]:


s = "5"
print(s + 5)


# In[21]:


num = int(input())
print(num * 2)


# In[22]:


first, second = input().split()
print((ord(first) + ord(second)))


# In[23]:


#SCENARIO 2: EMPLOYEE LOGIN SYSTEM

a=[101,205,150,300,250]
key=300
found=False
for i in range(len(a)):
    if a[i]==key:
        print("login successful")
        found=True
        break
    if not found:
        print("login not successful")


# In[24]:


#SCENARIO 2: EMPLOYEE LOGIN SYSTEM

a=[101,205,150,300,250]
key=300
found=False
for i in range(len(a)):
    if a[i]==key:
        print("login successful")
        found=True
        break
    if not found:
        print("login not successful")


# In[25]:


#SCENARIO 4: FLIGHT PASSENGER CHECK

b=[501,205,703,101,402]
key=703
found=False
for i in range(len(b)):
    if b[i]==key:
        print("Passenger found")
        found=True
        break
    if not found:
        print("Passenger not found")


# In[26]:


#SCENARIO 7: CRICKET TEAM SELECTION

c=[7,18,45,10,33]
key=10
found=False
for i in range(len(c)):
    if c[i]==key:
        print("Player selected")
        found=True
        break
    if not found:
        print("Player not selected")


# In[27]:


#SCENARIO 8 COMPANY ASSET TRACKING

d=[100,200,300,400,500,600,700,800]
key=700
left=0
right=len(d)-1
while left<=right:
    mid=(left+right)//2
    if d[mid]==key:
        print("found at index:",mid)
        break
    elif key>d[mid]:
        left=mid+1
    else:
        right=mid-1


# In[30]:


#SCENARIO 1: ATM CARD  VERIFICATION

e=int(input())
key=[]
left=0
right=len(e)-1
while left<=right:
    mid=(left+right)//2
    if e[mid]==key:
        print("found at index:",mid)
        break
    elif key>e[mid]:
        left=mid+1
    else:
        right=mid-1


# In[32]:


#SCENARIO 3 : ONLINE EXAM REGISTRATION

d=[100,200,300,400,500]
key=350
left=0
right=len(d)-1
found = False
while left<=right:
    mid=(left+right)//2
    if d[mid]==key:
        print("student registered")
        break
    elif key>d[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("not registerd")


# In[33]:


#SCENARIO 5 : E-COMMERCE PRODUCT SEARCH

aa=[1001,1002,1003,1004,1005]
key=1004
left=0
right=len(aa)-1
while left<=right:
    mid=(left+right)//2
    if aa[mid]==key:
        print("product available")
        break
    elif key>aa[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("product not available")


# In[34]:


#SCENARIO 5 : E-COMMERCE PRODUCT SEARCH

aa=[1001,1002,1003,1004,1005]
key=1004
left=0
right=len(aa)-1
found=False
while left<=right:
    mid=(left+right)//2
    if aa[mid]==key:
        print("product available")
        found=True
        break
    elif key>aa[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("product not available")


# In[35]:


#SCENARIO 6 : HOSPITAL PATIENT SEARCH

ab=[120,140,160,180,200]
key=180
left=0
right=len(ab)-1
found=False
while left<=right:
    mid=(left+right)//2
    if ab[mid]==key:
        print("patient record found")
        found=True
        break
    elif key>ab[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("patient record not found")


# In[31]:


#SCENARIO 1: ATM CARD  VERIFICATION

e=int(input())
k=[]
for i in range(e):
    k.append(int(input()))

key=int(input())
left=0
right=len(k)-1
while left<=right:
    mid=(left+right)//2
    if k[mid]==key:
        print("found at index:",mid)
        break
    elif key>k[mid]:
        left=mid+1
    else:
        right=mid-1
else:
    print("not found")


# In[36]:


#SCENARIO 2: EMPLOYEE LOGIN SYSTEM

a=[101,205,150,300,250]
key=300
found=False
for i in range(len(a)):
    if a[i]==key:
        print("login successful")
        found=True
        break
    if not found:
        print("login not successful")


# In[37]:


#SCENARIO 3 : ONLINE EXAM REGISTRATION

d=[100,200,300,400,500]
key=350
left=0
right=len(d)-1
found = False
while left<=right:
    mid=(left+right)//2
    if d[mid]==key:
        print("student registered")
        break
    elif key>d[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("not registerd")


# In[38]:


#SCENARIO 4: FLIGHT PASSENGER CHECK

b=[501,205,703,101,402]
key=703
found=False
for i in range(len(b)):
    if b[i]==key:
        print("Passenger found")
        found=True
        break
    if not found:
        print("Passenger not found")


# In[39]:


#SCENARIO 5 : E-COMMERCE PRODUCT SEARCH

aa=[1001,1002,1003,1004,1005]
key=1004
left=0
right=len(aa)-1
found=False
while left<=right:
    mid=(left+right)//2
    if aa[mid]==key:
        print("product available")
        found=True
        break
    elif key>aa[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("product not available")


# In[40]:


#SCENARIO 6 : HOSPITAL PATIENT SEARCH

ab=[120,140,160,180,200]
key=180
left=0
right=len(ab)-1
found=False
while left<=right:
    mid=(left+right)//2
    if ab[mid]==key:
        print("patient record found")
        found=True
        break
    elif key>ab[mid]:
        left=mid+1
    else:
        right=mid-1
if not found:
    print("patient record not found")


# In[41]:


#SCENARIO 7: CRICKET TEAM SELECTION

c=[7,18,45,10,33]
key=10
found=False
for i in range(len(c)):
    if c[i]==key:
        print("Player selected")
        found=True
        break
    if not found:
        print("Player not selected")


# In[42]:


#SCENARIO 8 COMPANY ASSET TRACKING

d=[100,200,300,400,500,600,700,800]
key=700
left=0
right=len(d)-1
while left<=right:
    mid=(left+right)//2
    if d[mid]==key:
        print("found at index:",mid)
        break
    elif key>d[mid]:
        left=mid+1
    else:
        right=mid-1


# In[43]:


#SCENARIO 8 COMPANY ASSET TRACKING

d=[100,200,300,400,500,600,700,800]
key=400
left=0
right=len(d)-1
while left<=right:
    mid=(left+right)//2
    if d[mid]==key:
        print("found at index:",mid)
        break
    elif key>d[mid]:
        left=mid+1
    else:
        right=mid-1


# In[44]:


#BUBBLE SORT(1. Student Marks Sorting (Bubble Sort))

arr=[75, 90, 65, 85, 70]
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]>arr[j]:
            arr[i],arr[j]=arr[j],arr[i]
print(arr)


# In[45]:


#BUBBLE SORT(2. Product Price Sorting (Bubble Sort))

a=[1200, 500, 2500, 800]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]>a[j]:
            a[i],a[j]=a[j],a[i]
print(a)


# In[46]:


#SELECTION SORTING(3. Student Ranking (Selection Sort))a

a=[88, 72, 95, 60, 81]
n=len(a)
for i in range(n):
    min=i
    for j in range(i+1,n):
        if a[j]<a[min]:
            min=j
    a[i],a[min]=a[min],a[i]
print(a)


# In[47]:


#SELECTION SORT(4. Book ID Sorting (Selection Sort))

ar=[104, 101, 109, 102]
k=len(ar)
for i in range(k):
    min =i
    for j in range(i+1,k):
        if ar[j]<ar[min]:
            min=j
    ar[i],ar[min]=ar[min],ar[i]
print(ar)


# In[48]:


#SELECTION SORT(5. Employee Age Sorting (Selection Sort))

b=[35, 28, 42, 25, 31]
l=len(b)
for i in range(l):
    min = i
    for j in range(i+1,l):
        if b[j]<b[min]:
            min = j
    b[i],b[min]=b[min],b[i]
print(b)


# In[51]:


#INSERTION SORTING(6. Card Sorting (Insertion Sort))

A=[7, 3, 9, 1, 5]
for i in range(1,len(A)):
    key=A[i]
    j=i-1
    while j>=0 and A[j]>key:
        A[j+1]=A[j]
        j-=1
    A[j+1]=key
print(A)


# In[52]:


#INSERTION SORTING(7. Entered Marks Sorting (Insertion Sort)}

a=[60, 50, 70, 40]
for i in range(len(a)):
    key=a[i]
    j=i-1
    while j>=0 and a[j]>key:
        a[j+1]=a[j]
        j-=1
    a[j+1]=key
print(a)


# In[1]:


#8. Contact Number Sorting

b=[9876, 4567, 1234, 7890]
for i in range(len(b)):
    key=b[i]
    j=i-1
    while j>=0 and b[j]>key:
        b[j+1]=b[j]
        j-=1
    b[j+1]=key
print(b)


# In[1]:


#MERGE SORTING(9. Student Record Sorting (Merge Sort))

k=[55, 12, 89, 34, 23, 78]
left=[55, 12, 89]
right=[34,23,78]
res=[]
i=j=0
while i<len(left) and j<len(right):
    if left[i]<right[j]:
        res.append(left[i])
        i+=1
    else:
        res.append(right[j])
        j+=1
while i<len(right):
    res.append(right[i])
    j+=1
print(res)


# In[ ]:




