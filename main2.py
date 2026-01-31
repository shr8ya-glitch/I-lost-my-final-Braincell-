import array as ar
a=ar.array('i',[1,2,3,4,3,3,5,5,7])
print("original array"+str(a))
print("the no of repeatations of 3:"+str(a.count((3))))
print("the no of repeatations of 3:"+str(a.count((5))))
a.reverse()
print("reverse of array:")
print(str(a))