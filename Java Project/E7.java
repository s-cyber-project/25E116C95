class Node{
    int data;
    Node next;
    Node(int data){
        this.data=data;
        this.next=null;
    }
}
public class E7 {
    Node head=null;
    public void addLast(int data){   
        Node newNode=new Node(data);
        if(head==null){
            head=newNode;
            return;
        }
        Node temp=head;
        while(temp.next!=null){
            temp=temp.next;
        }
        temp.next=newNode;
    }
    public void show(){   
        if(head==null){
            System.out.println("null");
            return;
        }
        Node temp=head;
        while(temp!=null){
            System.out.print(temp.data+" -> ");
            temp=temp.next;
        }
        System.out.println("null");
    }
    public void Q1(int data){
        Node newNode = new Node(data);
        if(head==null){
            head=newNode;
            return;
        }
        if(data<=head.data){
            newNode.next=head;
            head=newNode;
            return;
        }else{
            addLast(data);
        }
    }
    public void rev(){
        if(head==null || head.next==null){
            return;
        }
        Node cur=head;
        Node nxt=null;
        Node prev=null;
        while(cur!= null){
            nxt=cur.next;
            cur.next=prev;
            prev=cur;
            cur=nxt;
        }
        head=prev;
    }
    public static void main(String[] args) {
        E7 n=new E7();
        n.addLast(4);
        n.addLast(3);
        n.addLast(5);
        n.Q1(5);
        n.rev();
        n.show();
    }
}
