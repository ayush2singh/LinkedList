
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

def appendLL(new_node,head):
    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=new_node
    return head

def deleteLast(head):
    temp=head
    while temp.next.next is not None:
        temp=temp.next
    temp.next=None
    return head

def traverse(head):
    temp=head
    while temp is not None:
        print(temp.data)
        temp=temp.next
    
if __name__=="__main__":
    n=int(input("enter number of elements:"))
    arr=list(map(int,input().split()))
    head=Node(arr[0])
    for i in range(1,len(arr)):
        arr[i]=Node(arr[i])
        head=appendLL(arr[i],head)
    head=deleteLast(head)
    traverse(head)