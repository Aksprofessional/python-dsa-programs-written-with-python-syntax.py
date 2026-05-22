#printing double of each no.s using list comprehension
lis=[i*i for i in range(1,21)]
print(lis)





#make this list of no.s with frequency having 1
numbers = [2, 2, 3, 3, 3, 4]
freq_dict = {}

for num in numbers:
    if num in freq_dict:
        freq_dict[num] += 1  # If number exists, increase count
    else:
        freq_dict[num] = 1   # If number is new, start at 1

print(list(freq_dict.keys()))

for key,value in freq_dict.items():
    if value==1:
        print(key)
        break





#get even no.s from nested list
l=[]
input=[[1,2,3],[4,5,6],[7,8]]
for n in input:
    for i in n:
        if i%2==0:
            l.append(i)

print(l)






#find missing number
Input=[1,2,3,5]
N=5
mini=min(Input)
maxm=max(Input)

for i in range(mini,maxm):
    if i not in Input:
        ans=i

print(ans)

#sum one you can do






#list of prime no.s from 1 to 10
l=[]
for i in range(2,11):
    for n in range(2,i):
        if i%n==0:
            break
    else:
        l.append(i)

print(l)






#swap no.s
a=5;b=10
a,b=b,a
print(a,b)





#reverse a number
n=1234
print(int(str(n)[::-1]))




s='aaabb'
lis=[]

for i in range(0,len(s)):
    char=s[i]
    if char not in lis:
        lis.append(s[i])
        lis.append(s.count(s[i]))

print(lis)