# Q3. Delete an element from the front of a Queue.

queue = [10, 20, 30, 40]

if len(queue) == 0:
    print("Queue is Empty")
else:
    deleted = queue.pop(0)
    print("Deleted Element:", deleted)

print("Queue:", queue)