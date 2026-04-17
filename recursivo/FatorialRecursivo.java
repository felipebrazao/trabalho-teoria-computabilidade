import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class FatorialRecursivo {

    public static long fatorial(int n, List<String> trace) {
        trace.add("(call,(" + n + ",0))");
        if (n == 0) {
            trace.add("(base,(0,1))");
            return 1;
        }
        long sub = fatorial(n - 1, trace);
        long resultado = (long) n * sub;
        trace.add("(ret,(" + n + "," + resultado + "))");
        return resultado;
    }

    public static void main(String[] args) {
        System.setOut(new PrintStream(System.out, true, StandardCharsets.UTF_8));
        Scanner sc = new Scanner(System.in, StandardCharsets.UTF_8);

        System.out.print("Digite n: ");
        int n = sc.nextInt();
        sc.close();

        List<String> trace = new ArrayList<>();

        long resultado = fatorial(n, trace);

        String sep = "=".repeat(68);
        System.out.println("\n" + sep);
        imprimirTrace(trace);
        System.out.println("\n  > Resultado:  acc = " + resultado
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
