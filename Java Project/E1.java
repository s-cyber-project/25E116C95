public class E1{
    public static int sumdig(int n){
        if(n==0){
            return n;
        }
        if(n%2==0){
            return sumdig(n/10)+(n%10);
        }else{
            return sumdig(n/10);
        }
    }
    public static int fac(int n){
        if(n==0){
            return 1;
        }
        return n*fac(n-1);
    }
    public static int fib(int n){
        if(n==1 || n==2){
            return n-1;
        }
        return fib(n-1)+fib(n-2);
    }
    public static void main(String[] args){
        System.out.println(sumdig(208435));
        System.out.println(fac(4));
        System.out.println(fib(4));
    }
}