class PriorityQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, pat_id, pat_name, priority):
        patient = [pat_id, pat_name, priority]
        self.queue.append(patient)
        print(patient, "Patient added successfully")

    def is_empty(self):
        return len(self.queue)==0

    def display_next(self):
        if self.is_empty():
            print("Queue is empty")
        else:
            next_patient= min(self.queue,key =  lambda x:x[2])
            print("Next patient")
            print("patient id", next_patient[0])
            print("patient name", next_patient[1])
            print("priority", next_patient[2])



q=PriorityQueue()

q.enqueue(1,"Sonal",3)
q.enqueue(2,"Snehal",1)
q.enqueue(3,"Sakshi",4)
q.enqueue(4,"Neha",5)
q.enqueue(5,"Komal",2)

q.display_next()
q.display_next()