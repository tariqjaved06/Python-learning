x=[4,1,0,19,3,4,1,8,0]

num_find=int(input('plz enter the number you want to find in the list :'))
count=0
for i in range(len(x)):
	if num_find==x[i]:
		count=count+1 # this is used to find how many times this number found  
				# equvilant 'count+=1'
		print(num_find, 'found at index ' , i)
print(num_find, 'found', count , 'times in the list')