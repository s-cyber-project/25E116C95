public class E3 {
    public static void selectionSort(int[] arr){  //O(N^2)
        for(int i=0;i<arr.length-1;i++){
            int pos=i;
            for(int j=i+1;j<arr.length;j++){
                if(arr[pos]>arr[j]){
                    pos=j;
                }
            }
            if(pos!=i){
                int t=arr[pos];
                arr[pos]=arr[i];
                arr[i]=t;
            }
        }
    }
    public static void insertionSort(int[] arr){ //O(N^2)
        for(int i=1;i<arr.length;i++){
            int min=arr[i];
            int j=i-1;
            while(j>=0 && arr[j]>min){
                arr[j+1]=arr[j];
                j--;
            }
            arr[j+1]=min;
        }
    }
    public static void bubbleSort(int[] arr){ //O(N^2)
        for(int i=0;i<arr.length-1;i++){
            for(int j=i+1;j<arr.length;j++){
                if(arr[i]>arr[j]){
                    int t=arr[i];
                    arr[i]=arr[j];
                    arr[j]=t;
                }
            }
        }
    }
    public static void main(String[] args) {
        int[] arr={7,5,2,3,1,4,9};
        // bubbleSort(arr);ds                                                         
        // selectionSort(arr);
        insertionSort(arr);
        for(int i:arr){
            System.out.print(i+" ");
        }
    }
}
