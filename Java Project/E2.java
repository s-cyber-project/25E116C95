public class E2 {
    public static String hex(int d){
        if(d==0){
            return "";
        }
        int k=d%16;String c="";
        if(k<10){
            c=""+k;
        }else{
            c=""+(char)('A'+(k-10));
        }
        return hex(d/16)+c;
    }
    public static String oct(int d){
        if(d==0){
            return "";
        }
        return (d%8)+oct(d/8);
    }
    public static void towerOfHanoi(int n,char s,char h,char d){
        if(n==1){
            System.out.println("Shift disk "+n+" from "+s+" to "+d);
            return;
        }
        towerOfHanoi(n-1, s, d, h);
        System.out.println("Shift disk "+n+" from "+s+" to "+d);
        towerOfHanoi(n-1, h, s, d);
    }
    public static void main(String[] args) {
        System.out.println(oct(8));
        // towerOfHanoi(3,'A','B','C');
    }
}
