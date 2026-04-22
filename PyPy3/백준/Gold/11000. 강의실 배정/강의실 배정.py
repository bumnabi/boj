import heapq

N=int(input())
arr=[tuple(map(int,input().split())) for _ in range(N)]

arr.sort()
meeting_room=[]
heapq.heappush(meeting_room,arr[0][1])

for start,end in arr[1:]:
    if start < meeting_room[0]:
        heapq.heappush(meeting_room,end)
    else:
        heapq.heappop(meeting_room)
        heapq.heappush(meeting_room,end)
        
print(len(meeting_room))