# Q5. Implement a Queue of fixed size and check Overflow and Underflow.

queue = []
size = 3

# Enqueue operation
if len(queue) < size:
    queue.append(10)
    queue.append(20)
    queue.append(30)
    print("Queue:", queue)

# Overflow condition
if len(queue) == size:
    print("Queue Overflow")

# Dequeue operation
if len(queue) == 0:
    print("Queue Underflow")
else:
    print("Deleted:", queue.pop(0))

print("Final Queue:", queue)