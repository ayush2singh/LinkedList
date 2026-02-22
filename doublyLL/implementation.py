class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None

def traverseDLL(head):
    temp=head
    while temp is not None:
        print(temp.data)
        temp=temp.next
    
def traverseBack(tail):
    temp=tail
    while temp is not None:
        print(temp.data)
        temp=temp.prev

def append(new_node,tail):
    tail.next=new_node
    new_node.prev=tail
    tail=new_node
    return tail

def insertAtBeg(new_node,head):
    new_node.next=head
    head.prev=new_node
    head=new_node
    return head

if __name__=="__main__":
    n=int(input("enter number of elements:"))
    arr=list(map(int,input().split()))
    head=tail=Node(arr[0])
    for i in range(1,len(arr)):
        tail=append(Node(arr[i]),tail)

    print("Forward traversal:")
    traverseDLL(head)
    print("Backward traversal:")
    traverseBack(tail)
    print("Inserting at beginning:")
    head=insertAtBeg(Node(0),head)
    traverseDLL(head)
