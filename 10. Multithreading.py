# Multithreading

# • A thread is a lightweight process that performs a specific task within a program
# • A thread is the smallest unit of execution in a process. Multiple threads in a process share the same code and global data but maintain their own stack and registers.
# • Multithreading allows you to run multiple threads concurrently within a single process, which is also known as thread-based parallelism
# • Multithreading is a technique that allows a program to execute multiple threads (smaller units of a process) concurrently.
# • Program can perform multiple tasks at the same time, enhancing its efficiency and responsiveness

# Key Threading Functions
# • start() → Begin thread execution
# • sleep() → Pause thread
# • join() → Wait for thread
# • Thread() → Create thread

# sleep() 
#     Pauses current thread 
#     Takes time as argument 
#     Used for delay 

# join()
#     Pauses current thread 
#     Takes thread object
#     Used for synchronization


# Lock
# • A Lock is a synchronization mechanism provided by the threading module that allows only one thread to access a shared resource at a time.
# • It prevents race conditions and ensures data consistency when multiple threads work on the same data. 
#     Create lock: lock = threading.Lock()
#     acquire(): lock.acquire()
#         • If the lock is free, the thread acquires it.
#         • If another thread already holds it, the thread waits.
#     release(): lock.release()
#         Other waiting threads can now acquire the lock.


# 1. Simple Thread Program
from threading import Thread
def task():
    print("Thread is running")
# Create thread
t = Thread(target=task)
# start thread
t.start()
# waiting for completion
t.join()
print("Main Program Ends")
print()


# Join function makes one thread wait until another thread finishes execution
from threading import Thread
from time import sleep
def task():
    for i in range(3):
        print(i)
        sleep(1)
t = Thread(target=task)
t.start()
t.join()
print("Main Thread Ends")
print()


# sleep function is used to pause a thread for a specified time.
from threading import Thread
from time import sleep
def task():
    for i in range(5):
        print(i)
        sleep(1)
t = Thread(target=task)
t.start()
t.join()
print()


# Two Threads
from threading import Thread
import time
def numbers():
    for i in range(1, 6):
        print(i)
        time.sleep(1)
def alphabets():
    for ch in ['A', 'B', 'C', 'D', 'E']:
        print(ch)
        time.sleep(2)
t1 = Thread(target=numbers)
t2 = Thread(target=alphabets)
t1.start()
t2.start()
t1.join()
t2.join()
print("Finished")
print()


# Even and Odd threads
from threading import Thread
from time import sleep
def even():
    for i in range(2, 11, 2):
        print("Even:", i)
        sleep(1)
def odd():
    for i in range(1, 10, 2):
        print("Odd:", i)
        sleep(1)
t1 = Thread(target=even)
t2 = Thread(target=odd)
t1.start()
t2.start()
t1.join()
t2.join()
print("Number Generation Completed")
print()


# Function call using args
import threading
import time
def square(num):
    print(f"Square: {num * num}")
    time.sleep(1)
def cube(num):
    print(f"Cube: {num * num * num}")
    time.sleep(2)
# Create threads using threading module.thread function
t1 = threading.Thread(target=square, args=(4,))  # args takes tuple so give comma
t2 = threading.Thread(target=cube, args=(4,))
# Start threads
t1.start()
t2.start()
# Wait for completion
t1.join()
t2.join()
print("Done!")
print()


# Create three threads to perform: Product Search, Add to Cart, Payment Processing
import threading
import time
# Function for Product Search
def product_search():
    print("Searching products...")
    time.sleep(2)
    print("Products found successfully.")
# Function for Add to Cart
def add_to_cart():
    print("Adding product to cart...")
    time.sleep(3)
    print("Product added to cart successfully.")
# Function for Payment Processing
def payment_processing():
    print("Processing payment...")
    time.sleep(4)
    print("Payment completed successfully.")
print("Online Shopping Started...\n")
# Create Threads
t1 = threading.Thread(target=product_search)
t2 = threading.Thread(target=add_to_cart)
t3 = threading.Thread(target=payment_processing)
# Start Threads
t1.start()
t2.start()
t3.start()
# Wait for all threads to complete
t1.join()
t2.join()
t3.join()
print("\nOrder placed successfully.")
print("Thank you for shopping!")
print()


# Multiple threads
import threading
import time
def music():
    print("Playing Music")
    time.sleep(3)
def download():
    print("Downloading")
    time.sleep(2)
def chat():
    print("Chatting")
    time.sleep(1)
t1 = threading.Thread(target=music)
t2 = threading.Thread(target=download)
t3 = threading.Thread(target=chat)
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print()


# Assignment question
import threading
import time
orders_processed = 0
lock = threading.Lock()
# Order Verification
def verify_order():
    global orders_processed
    for i in range(3):
        print(f"{threading.current_thread().name}: Verifying Order {i+1}")
        time.sleep(2)
        lock.acquire()
        orders_processed += 1
        lock.release()
# Payment Processing
def process_payment():
    global orders_processed
    for i in range(3):
        print(f"{threading.current_thread().name}: Processing Payment {i+1}")
        time.sleep(1)
        lock.acquire()
        orders_processed += 1
        lock.release()
# Inventory Update
def update_inventory():
    global orders_processed
    for i in range(3):
        print(f"{threading.current_thread().name}: Updating Stock {i+1}")
        time.sleep(1.5)
        lock.acquire()
        orders_processed += 1
        lock.release()
# Creating Threads
t1 = threading.Thread(target=verify_order, name="Verification Thread")
t2 = threading.Thread(target=process_payment, name="Payment Thread")
t3 = threading.Thread(target=update_inventory, name="Inventory Thread")
# Starting Threads
t1.start()
t2.start()
t3.start()
# Waiting for Completion
t1.join()
t2.join()
t3.join()
print("\nAll threads completed.")
print("Total Operations Processed:", orders_processed)
print()