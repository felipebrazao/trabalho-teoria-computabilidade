/*
 * fatorial_monolitico.c
 * Programa Monolítico — Fatorial (n!)
 * Teoria da Computabilidade — AV1
 *
 * Implementação monolítica: controle de fluxo realizado EXCLUSIVAMENTE
 * através de rótulos e saltos explícitos (goto), sem nenhuma estrutura
 * de controle de alto nível (for, while, do-while, if-else com bloco).
 *
 * Instruções rotuladas (compatíveis com a Máquina de Traços):
 *
 *   L1: x   := n
 *   L2: acc := 1
 *   L3: if x = 0 goto L6
 *   L4: acc := acc * x
 *   L5: x   := x - 1 ; goto L3
 *   L6: HALT  (resultado = acc)
 *
 * Compilar:  gcc fatorial_monolitico.c -o fatorial_monolitico
 * Executar:  ./fatorial_monolitico        (Linux)
 *            .\fatorial_monolitico.exe    (Windows)
 */

#include <stdio.h>

int main(void)
{
    int n;
    int x;
    long long acc;

    printf("Digite n: ");
    scanf("%d", &n);

    /* ── L1: x := n ─────────────────────────────────────────────── */
L1:
    x = n;

    /* ── L2: acc := 1 ───────────────────────────────────────────── */
L2:
    acc = 1;

    /* ── L3: if x = 0 goto L6 ──────────────────────────────────── */
L3:
    if (x == 0) goto L6;

    /* ── L4: acc := acc * x ─────────────────────────────────────── */
L4:
    acc = acc * x;

    /* ── L5: x := x - 1 ; goto L3 ──────────────────────────────── */
L5:
    x = x - 1;
    goto L3;

    /* ── L6: HALT ───────────────────────────────────────────────── */
L6:
    printf("Fatorial de %d = %lld\n", n, acc);

    return 0;
}
