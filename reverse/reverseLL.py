import sys
import os
parent_dir = os.path.abspath(r'C:\Users\AYUSH\Documents\LinkedList')
if parent_dir not in sys.path:
    sys.path.append(parent_dir)
from Implementation.Implementation import Node, traverse, appendLL

def reverseLL(head):
    prev=None
    next=None
    curr=head
    while curr is not None:
        next=curr.next
        curr.next=prev
        prev=curr
        curr=next
    head=prev
    return head

if __name__=="__main__":
    n=int(input("enter number of elements:"))
    arr=list(map(int,input().split()))
    head=Node(arr[0])
    for i in range(1,len(arr)):
        arr[i]=Node(arr[i])
        head=appendLL(arr[i],head)
    print("Linked List:")
    traverse(head)
    print("Reversed Linked List:")
    head=reverseLL(head)
    traverse(head)
