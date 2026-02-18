arr=[10,33,60,45,20,99,40,70]
def bubble(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

bubble(arr)
print(arr)
