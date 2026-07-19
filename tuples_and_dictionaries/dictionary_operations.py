student_info = {'name':'tariq',
              'prog' : 'ELC',
              'regno':95,
              'department':'physics'}

print(student_info['regno'])
print(student_info.keys())

key=list(student_info.keys())

print(key[1])

student_info = {'name':'tariq',
                'prog' : 'ELC',
                'regno':  95,
                'department':'physics',
              }
# you can add a key value pair after making the dictionary and also we can write it in a single line like a list
student_info['course']='csc101' #add key value pair in dictionary
print(student_info)
# z = list(student_info.keys())
# y = list (student_info.values())
# for i in range(len(z)):
#     print(z[i], ':', y[i])

print(len(student_info),'key values pairs of the dictionary asre as follows:')
key= list(student_info.keys())
for i in key:
    print(i , end=':')
    print(student_info[i])

# method store dictionary into dictionary

student_info = {'tariq':{'prog' : 'ELC',
                        'regno':  95,
                        'department':'physics',
                        'age':19    },
                'Ahmed':{'prog' : 'ELC',
                        'regno':  60,
                        'department':'physics',
                        'age':26},
                'Qasim':{'prog' : 'ELC',
                        'regno':  76,
                        'department':'physics',
                        'age':21,   }}
#     print(z[i], ':', y[i])
print(student_info['Ahmed']['age'])


        
        