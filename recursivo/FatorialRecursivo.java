import java.util.Scanner;

/**
 * FatorialRecursivo.java
 * Programa Recursivo — Fatorial (n!)
 * Teoria da Computabilidade — AV1
 *
 * Implementação recursiva: o método fatorial() chama a si próprio,
 * reduzindo o problema a um subproblema menor até atingir a condição-base.
 *
 * Condição-base de parada: n = 0  →  fatorial(0) = 1
 * Caso recursivo:          n > 0  →  fatorial(n) = n * fatorial(n - 1)
 *
 * Compilar: javac FatorialRecursivo.java
 * Executar: java  FatorialRecursivo
 */
public class FatorialRecursivo {

    /**
     * Calcula n! recursivamente.
     *
     * @param n inteiro não-negativo
     * @return  n!
     */
    public static long fatorial(int n) {
        // ── Condição-base de parada ──────────────────────────────────
        if (n == 0) {
            return 1;
        }
        // ── Chamada recursiva ────────────────────────────────────────
        return n * fatorial(n - 1);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Digite n: ");
        int n = sc.nextInt();
        sc.close();

        long resultado = fatorial(n);
        System.out.println("Fatorial de " + n + " = " + resultado);
    }
}
