#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
maquina_tracos.py
Máquina de Traços — Fatorial (n!)
Teoria da Computabilidade — AV1

Simula dois programas monolíticos normalizados (P1 e P2) através de
instruções rotuladas e produz a cadeia de traços (fita) no formato:

    ⟨L1, σ1⟩ → ⟨L2, σ2⟩ → ... → ⟨L6, σn⟩

Onde cada par ⟨Lk, σk⟩ representa a configuração da Máquina de Traços
no instante em que a instrução Lk está prestes a ser executada, com σk
sendo o estado da memória naquele momento.

─────────────────────────────────────────────────────────────────────
P1 — Monolítico/Iterativo REGRESSIVO (equivalente ao C com goto e ao
     FatorialIterativo.java com for(i=n; i>0; i--)):

   L1: x   := n
   L2: acc := 1
   L3: if x = 0  goto L6
   L4: acc := acc * x
   L5: x   := x - 1 ; goto L3
   L6: HALT  (resultado = acc)

P2 — Iterativo PROGRESSIVO (versão alternativa, conta de 1 até n):

   L1: i   := 1
   L2: acc := 1
   L3: if i > n  goto L6
   L4: acc := acc * i
   L5: i   := i + 1 ; goto L3
   L6: HALT  (resultado = acc)
─────────────────────────────────────────────────────────────────────
Análise de equivalência:
  • EQUIVALÊNCIA FORTE: P1_monolitico e P1_iterativo usam a mesma
    sequência de instruções rotuladas → traços idênticos para qualquer n.
  • NÃO-EQUIVALÊNCIA:   P1 e P2 distinguem-se já no passo 2 (variável
    x vs. i, valores divergentes) → traços diferentes para n ≥ 1.

Executar: python maquina_tracos.py
"""

# ──────────────────────────────────────────────────────────────────────────
# Geração de traços
# ──────────────────────────────────────────────────────────────────────────

def gerar_trace_P1(n: int) -> list:
    """
    P1 — Regressivo (representa o monolítico C e o iterativo Java).
    Cada entrada do traço: (rótulo, estado_antes_da_execução).
    """
    estado = {'n': n}
    trace = []

    # ⟨L1, σ⟩  — prestes a executar: x := n
    trace.append(('L1', dict(estado)))
    estado['x'] = estado['n']

    # ⟨L2, σ⟩  — prestes a executar: acc := 1
    trace.append(('L2', dict(estado)))
    estado['acc'] = 1

    while True:
        # ⟨L3, σ⟩  — prestes a testar: if x = 0 goto L6
        trace.append(('L3', dict(estado)))

        if estado['x'] == 0:
            # condição verdadeira: salta para L6 (HALT)
            trace.append(('L6', dict(estado)))
            break

        # ⟨L4, σ⟩  — prestes a executar: acc := acc * x
        trace.append(('L4', dict(estado)))
        estado['acc'] = estado['acc'] * estado['x']

        # ⟨L5, σ⟩  — prestes a executar: x := x - 1 ; goto L3
        trace.append(('L5', dict(estado)))
        estado['x'] = estado['x'] - 1
        # goto L3 → próxima iteração do while

    return trace


def gerar_trace_P2(n: int) -> list:
    """
    P2 — Progressivo (versão alternativa com i crescendo de 1 até n).
    Cada entrada do traço: (rótulo, estado_antes_da_execução).
    """
    estado = {'n': n}
    trace = []

    # ⟨L1, σ⟩  — prestes a executar: i := 1
    trace.append(('L1', dict(estado)))
    estado['i'] = 1

    # ⟨L2, σ⟩  — prestes a executar: acc := 1
    trace.append(('L2', dict(estado)))
    estado['acc'] = 1

    while True:
        # ⟨L3, σ⟩  — prestes a testar: if i > n goto L6
        trace.append(('L3', dict(estado)))

        if estado['i'] > estado['n']:
            # condição verdadeira: salta para L6 (HALT)
            trace.append(('L6', dict(estado)))
            break

        # ⟨L4, σ⟩  — prestes a executar: acc := acc * i
        trace.append(('L4', dict(estado)))
        estado['acc'] = estado['acc'] * estado['i']

        # ⟨L5, σ⟩  — prestes a executar: i := i + 1 ; goto L3
        trace.append(('L5', dict(estado)))
        estado['i'] = estado['i'] + 1
        # goto L3 → próxima iteração do while

    return trace


# ──────────────────────────────────────────────────────────────────────────
# Formatação e exibição
# ──────────────────────────────────────────────────────────────────────────

def formatar_estado(estado: dict) -> str:
    """Formata {var: val, ...} como σ(acc=v, n=v, x=v) (ordenado)."""
    pares = ', '.join(f"{k}={v}" for k, v in sorted(estado.items()))
    return f"σ({pares})"


def exibir_trace(nome: str, trace: list) -> None:
    """Exibe a cadeia de traços no formato de fita."""
    largura = 68
    print(f"\n{'═' * largura}")
    print(f"  Traço — {nome}")
    print(f"{'═' * largura}")

    # Descreve cada instrução
    descricoes = {
        'L1': 'instrução L1',
        'L2': 'instrução L2',
        'L3': 'instrução L3  (teste)',
        'L4': 'instrução L4',
        'L5': 'instrução L5',
        'L6': 'L6 — HALT',
    }

    for idx, (rotulo, estado) in enumerate(trace):
        desc = descricoes.get(rotulo, rotulo)
        seta = ' →' if idx < len(trace) - 1 else '   '
        print(f"  ⟨{rotulo}, {formatar_estado(estado)}⟩{seta}   [{desc}]")

    resultado = trace[-1][1].get('acc', '?')
    print(f"\n  ► Resultado:  acc = {resultado}   (|trace| = {len(trace)} passos)")


# ──────────────────────────────────────────────────────────────────────────
# Comparação de equivalência forte
# ──────────────────────────────────────────────────────────────────────────

def comparar_traces(trace1: list, trace2: list, nome1: str, nome2: str) -> bool:
    """
    Verifica equivalência forte comparando os traços passo a passo.
    Dois programas são FORTEMENTE EQUIVALENTES para a entrada n se e
    somente se seus traços forem idênticos em rótulo e estado.
    """
    largura = 68
    print(f"\n{'─' * largura}")
    print(f"  Comparando: {nome1}")
    print(f"              {nome2}")
    print(f"{'─' * largura}")
    print(f"  Tamanho dos traços:  |t1| = {len(trace1)}   |t2| = {len(trace2)}")

    # Encontra o primeiro ponto de divergência
    divergencia = None
    for i, (passo1, passo2) in enumerate(zip(trace1, trace2)):
        if passo1 != passo2:
            divergencia = (i, passo1, passo2)
            break

    # Verifica se o tamanho difere após os passos comuns
    if divergencia is None and len(trace1) != len(trace2):
        passo = min(len(trace1), len(trace2))
        print(f"\n  Mesmos {passo} passos iniciais, mas comprimentos diferem.")
        print(f"  → Os programas NÃO são fortemente equivalentes.")
        return False

    if divergencia is not None:
        idx, p1, p2 = divergencia
        print(f"\n  Primeiro ponto de divergência: passo {idx + 1}")
        print(f"    {nome1[:30]:30s}  ⟨{p1[0]}, {formatar_estado(p1[1])}⟩")
        print(f"    {nome2[:30]:30s}  ⟨{p2[0]}, {formatar_estado(p2[1])}⟩")
        print(f"\n  → Os programas NÃO são fortemente equivalentes.")
        print(f"     (apesar de computarem a mesma função f(n)=n!,")
        print(f"      os traços divergem — equivalência de função ≠ equiv. forte)")
        return False

    print(f"\n  Todos os {len(trace1)} passos são idênticos (rótulo e estado).")
    print(f"  → Os programas SÃO fortemente equivalentes. ✓")
    return True


# ──────────────────────────────────────────────────────────────────────────
# Ponto de entrada
# ──────────────────────────────────────────────────────────────────────────

def main() -> None:
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║         MÁQUINA DE TRAÇOS — FATORIAL (n!)                        ║")
    print("║         Teoria da Computabilidade — AV1                          ║")
    print("╠══════════════════════════════════════════════════════════════════╣")
    print("║  P1 — Regressivo:  L1:x:=n  L2:acc:=1  L3:if x=0→L6            ║")
    print("║                    L4:acc:=acc*x  L5:x:=x-1→L3  L6:HALT         ║")
    print("║  P2 — Progressivo: L1:i:=1  L2:acc:=1  L3:if i>n→L6            ║")
    print("║                    L4:acc:=acc*i  L5:i:=i+1→L3  L6:HALT         ║")
    print("╚══════════════════════════════════════════════════════════════════╝")

    try:
        n = int(input("\nDigite o valor de n para análise (recomendado: 3): "))
        if n < 0:
            print("Erro: n deve ser >= 0.")
            return
    except ValueError:
        print("Erro: entrada inválida.")
        return

    # ── Gera os traços ────────────────────────────────────────────────────
    trace_p1_mono   = gerar_trace_P1(n)   # representa o C com goto
    trace_p1_iter   = gerar_trace_P1(n)   # representa o Java iterativo (mesma estrutura)
    trace_p2        = gerar_trace_P2(n)   # versão progressiva

    # ── Exibe cada traço ──────────────────────────────────────────────────
    exibir_trace(f"P1 — Monolítico C / Iterativo Java  (regressivo, n={n})",
                 trace_p1_mono)
    exibir_trace(f"P2 — Iterativo progressivo           (n={n})",
                 trace_p2)

    # ════════════════════════════════════════════════════════════════════
    # ANÁLISE DE EQUIVALÊNCIA FORTE
    # ════════════════════════════════════════════════════════════════════
    largura = 68
    print(f"\n{'#' * largura}")
    print(f"  CASO 1 — EQUIVALÊNCIA FORTE  (P1_monolítico vs P1_iterativo)")
    print(f"  Ambos usam a mesma normalização regressiva (mesmas instruções).")
    print(f"{'#' * largura}")
    comparar_traces(
        trace_p1_mono, trace_p1_iter,
        "P1_monolítico (C/goto)",
        "P1_iterativo  (Java/for)"
    )

    print(f"\n{'#' * largura}")
    print(f"  CASO 2 — NÃO-EQUIVALÊNCIA    (P1 regressivo vs P2 progressivo)")
    print(f"  Mesma função computada, mas traços divergem a partir do passo 2.")
    print(f"{'#' * largura}")
    comparar_traces(
        trace_p1_mono, trace_p2,
        "P1 — regressivo (x=n..1)",
        "P2 — progressivo (i=1..n)"
    )

    print(f"\n{'═' * largura}")
    print(f"  CONCLUSÃO")
    print(f"{'═' * largura}")
    print(f"  • Equivalência de função: P1 e P2 computam f(n) = n! para todo n.")
    print(f"  • Equivalência forte:     exige traços idênticos passo a passo.")
    print(f"  • P1 e P2 NÃO são fortemente equivalentes pois suas cadeias")
    print(f"    de traços diferem na variável de controle e na ordem de")
    print(f"    multiplicação (n×(n-1)×…×1  vs  1×2×…×n), evidenciando que")
    print(f"    equivalência de função não implica equivalência forte.")
    print(f"{'═' * largura}\n")


if __name__ == "__main__":
    main()
