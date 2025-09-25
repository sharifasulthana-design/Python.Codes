#Array of Integers (First and last Element)
array=[10,20,30,40,50]
print("First Element:",array[0])
print("Last Element:",array[-1])

#Slice from index 2 to 5
import array
arr=array.array('i',[10,20,30,40,50])
print("Elements from index 2 to 5:", arr[2:6])

#slice using negative index
arr=array.array('i',[10,20,30,40,50])
slice_arr=arr[-5:-2]
print("slicied array with negative index:",slice_arr)

#Slice Every Second Element
array=[10,20,30,40,50,60]
sec_elnt=array[::2]
print("Every second Element:",sec_elnt) 

#Slicing First four Element and there Sum
array=[5,10,15,20,25,30]
slice=array[:4]
total =0
for num in slice:
    total += num
print("Slicied Elements:",slice)
print("sum",total)

#reversed Array
import array
arr=array.array('i',[1,2,3,4,5,6])
rev_arr=arr[::-1]
print("Revrsed Array:",rev_arr)