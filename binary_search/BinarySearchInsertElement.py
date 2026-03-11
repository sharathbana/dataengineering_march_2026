arr = [21,23,28,34,67,85]
target = 20

left = 0
right = len(arr)-1

while left <= right:
    mid = (left+right)//2
    if target == arr[mid]:
        print(mid)
        break
    elif target <= arr[mid]:
        right = mid-1
    elif target >= arr[mid]:
        left = mid+1
else:
    print(left)
