import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class FatorialIterativo {

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));
        Scanner sc = new Scanner(System.in, StandardCharsets.UTF_8);

        System.out.print("Digite n: ");
        int n = sc.nextInt();
        sc.close();

        List<String> trace = new ArrayList<>();

        int x = 0;
        long acc = 0;
        trace.add("(L1,(" + x + "," + acc + "))");
        x = n;      

        trace.add("(L2,(" + x + "," + acc + "))");
        acc = 1;                   

        while (true) {
            trace.add("(L3,(" + x + "," + acc + "))");
            if (x == 0) {
                trace.add("(L6,(" + x + "," + acc + "))"); 
                break;
            }

            trace.add("(L4,(" + x + "," + acc + "))");
            acc = acc * x;          

            trace.add("(L5,(" + x + "," + acc + "))");
            x = x - 1;             
        }

        String sep = "=".repeat(68);
        System.out.println("\n" + sep);
        imprimirTrace(trace);
        System.out.println("\n  > Resultado:  acc = " + acc
                         + "   (|trace| = " + trace.size() + " passos)");
        System.out.println(sep);
    }

    private static void imprimirTrace(List<String> passos) {
        int porLinha = 4;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < passos.size(); i++) {
            sb.append(passos.get(i));
            if (i < passos.size() - 1) {
                sb.append(" -> ");
                if ((i + 1) % porLinha == 0) {
                    sb.append("\n  ");
                }
            }
        }
        System.out.println("  " + sb);
    }
}
