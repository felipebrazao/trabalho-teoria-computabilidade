/*
 * fatorial_monolitico.c
 * Programa Monolítico — Fatorial (n!)
 * Teoria da Computabilidade — AV1
 *
 * Compilar:  gcc fatorial_monolitico.c -o fatorial_monolitico
 * Executar:  ./fatorial_monolitico        (Linux)
 *            .\fatorial_monolitico.exe    (Windows)
 */

#include <stdio.h>
#include <string.h>

#define MAX_TRACE 1000
#define SEP_LEN   68

static char trace[MAX_TRACE][64];
static int  trace_len = 0;

static void add_trace(const char *rotulo, int x, long long acc) {
    snprintf(trace[trace_len++], 64, "(%s,(%d,%lld))", rotulo, x, acc);
}

static void imprimir_trace(void) {
    int por_linha = 4;
    printf("  ");
    for (int i = 0; i < trace_len; i++) {
        printf("%s", trace[i]);
        if (i < trace_len - 1) {
            printf(" -> ");
            if ((i + 1) % por_linha == 0) {
                printf("\n  ");
            }
        }
    }
    printf("\n");
}

int main(void)
{
    int n;
    int x = 0;
    long long acc = 0;

    printf("Digite n: ");
    scanf("%d", &n);

L1:
    add_trace("L1", x, acc);
    x = n;

L2:
    add_trace("L2", x, acc);
    acc = 1;

L3:
    add_trace("L3", x, acc);
    if (x == 0) goto L6;

L4:
    add_trace("L4", x, acc);
    acc = acc * x;

L5:
    add_trace("L5", x, acc);
    x = x - 1;
    goto L3;

L6:
    add_trace("L6", x, acc);

    char sep[SEP_LEN + 1];
    memset(sep, '=', SEP_LEN);
    sep[SEP_LEN] = '\0';

    printf("\n%s\n", sep);
    imprimir_trace();
    printf("\n  > Resultado:  acc = %lld   (|trace| = %d passos)\n", acc, trace_len);
    printf("%s\n", sep);

    return 0;
}

