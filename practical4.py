class CircularQueue:
    def __init__(self, size):
        self.MAX_SIZE = size
        self.queue_array = [0] * self.MAX_SIZE
        self.FRONT = -1
        self.REAR = -1

    def is_full(self):
        return (self.REAR + 1) % self.MAX_SIZE == self.FRONT

    def is_empty(self):
        return self.FRONT == -1

    def enqueue(self, value):
        if self.is_full():
            print("Error: Queue is full.")
            return

        if self.is_empty():
            self.FRONT = 0
            self.REAR = 0
        else:
            self.REAR = (self.REAR + 1) % self.MAX_SIZE

        self.queue_array[self.REAR] = value
        print(f"{value} added to the queue.")

    def dequeue(self):
        if self.is_empty():
            print("Error: Queue is empty.")
            return -9999  # Return an error value

        dequeued_value = self.queue_array[self.FRONT]

        if self.FRONT == self.REAR:
            self.FRONT = -1
            self.REAR = -1
        else:
            self.FRONT = (self.FRONT + 1) % self.MAX_SIZE

        return dequeued_value

    def display_queue(self):
        if self.is_empty():
            print("Queue is empty.")
            return

        i = self.FRONT
        print("Queue elements:", end=" ")

        while i != self.REAR:
            print(self.queue_array[i], end=" ")
            i = (i + 1) % self.MAX_SIZE

        print(self.queue_array[self.REAR])

# Main execution
if __name__ == "__main__":
    # The user input includes a comment line with a student ID format.
    # This line is ignored in the Python conversion but acknowledged here.
    # //ENC222-0137/2024

    queue = CircularQueue(size=5)

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)
    queue.display_queue()

    dequeued = queue.dequeue()
    print(f"Dequeued value: {dequeued}")
    queue.display_queue()

    queue.enqueue(40)
    queue.enqueue(50)
    queue.enqueue(60)  # This will show the "Queue is full" error

    queue.display_queue()
