import java.util.ArrayList;

public class q2 {
    public static void main(String[] args) {

        int a = 1, b = 3;

        if (a == 0) {
            System.out.println("0");
            return;
        }

        String s = "";

        // Handle negative numbers
        if ((a < 0) ^ (b < 0)) {
            s += "-";
        }

        long n = Math.abs((long) a);
        long d = Math.abs((long) b);

        // Integer part
        s += n / d;

        long rem = n % d;

        // Exact division
        if (rem == 0) {
            System.out.println(s);
            return;
        }

        s += ".";

        ArrayList<Long> h = new ArrayList<>();
        ArrayList<Character> digits = new ArrayList<>();

        while (rem != 0) {

            // Same remainder means repetition has started
            if (h.contains(rem)) {
                int pos = h.indexOf(rem);

                String result = s;

                for (int j = 0; j < digits.size(); j++) {
                    if (j == pos) {
                        result += "(";
                    }
                    result += digits.get(j);
                }

                result += ")";

                System.out.println(result);
                return;
            }

            h.add(rem);

            rem *= 10;

            int digit = (int)(rem / d);
            digits.add((char)('0' + digit));

            rem %= d;
        }

        // Terminating decimal
        for (char ch : digits) {
            s += ch;
        }

        System.out.println(s);
    }
}
