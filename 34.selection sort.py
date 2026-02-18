data=[24,41,33,42,17]

def selection(data):
    n=len(data)
    for i in range(n-1):
        min=i
        for j in range(i+1,n):
            if data[j]<data[min]:
                min=j
                data[i],data[min]=data[min],data[i]
selection(data)
print(data)
    