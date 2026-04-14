import java.util.Scanner;

/**
 * FatorialIterativo.java
 * Programa Iterativo — Fatorial (n!)
 * Teoria da Computabilidade — AV1
 *
 * Implementação iterativa: controle de fluxo via estrutura de repetição
 * explícita (for), sem chamadas recursivas.
 *
 * Estrutura normalizada (compatível com a Máquina de Traços — P1):
 *   i começa em n e decrementa até 1  (contagem regressiva)
 *   isso espelha exatamente o programa monolítico em C com goto.
 *
 * Compilar: javac FatorialIterativo.java
 * Executar: java  FatorialIterativo
 */
public class FatorialIterativo {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Digite n: ");
        int n = sc.nextInt();
        sc.close();

        // Variáveis: acc (acumulador), i (contador regressivo)
        long acc = 1;

        // Estrutura de repetição — contagem regressiva de n até 1
        for (int i = n; i > 0; i--) {
            acc = acc * i;
        }

        System.out.println("Fatorial de " + n + " = " + acc);
    }
}
