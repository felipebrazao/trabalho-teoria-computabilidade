; fatorial_monolitico.asm
; Programa Monolítico — Fatorial (n!) em Assembly (NASM x86-64)
;
; Lógica MONOLÍTICA: controle de fluxo realizado EXCLUSIVAMENTE através
; de rótulos e saltos (jmp, jz), exatamente como o goto do programa em C.
;
; Mapeamento de variáveis para registradores:
;   n   → [var_n]  (memória .bss, lida via scanf)
;   x   → rbx      (contador regressivo: x := n, x--, enquanto x ≠ 0)
;   acc → r12      (acumulador: acc := 1, acc := acc * x)
;
; Rótulos — equivalência com o programa C e a Máquina de Traços:
;   L_INIT  → corresponde a L1 e L2 (x:=n, acc:=1)
;   L_TEST  → corresponde a L3       (if x=0 goto L_END)
;   L_BODY  → corresponde a L4 e L5  (acc:=acc*x; x:=x-1)
;   L_END   → corresponde a L6       (HALT / saída)
;
; ─────────────────────────────────────────────────────────────────────────
; Compilar (Windows — NASM + MinGW):
;   nasm -f win64 fatorial_monolitico.asm -o fatorial_monolitico.obj
;   gcc   fatorial_monolitico.obj -o fatorial_monolitico.exe
;
; Compilar (Linux — NASM + GCC):
;   nasm -f elf64 fatorial_monolitico.asm -o fatorial_monolitico.o
;   gcc   fatorial_monolitico.o  -o fatorial_monolitico -no-pie
;
; Executar:
;   .\fatorial_monolitico.exe    (Windows)
;   ./fatorial_monolitico        (Linux)
; ─────────────────────────────────────────────────────────────────────────

bits 64
default rel

; ── Dados ─────────────────────────────────────────────────────────────────
section .data
    msg_prompt  db  "Digite n: ", 0
    fmt_in      db  "%d", 0
    fmt_out     db  "Fatorial de %d = %lld", 10, 0

; ── Variáveis em BSS ──────────────────────────────────────────────────────
section .bss
    var_n   resd 1              ; int n (32-bit)

; ── Código ────────────────────────────────────────────────────────────────
section .text
    extern  printf
    extern  scanf
    global  main

main:
    ; ── Prólogo ─────────────────────────────────────────────────────────
    push    rbp
    mov     rbp, rsp
    push    rbx                 ; rbx é non-volatile (Windows x64 ABI)
    push    r12                 ; r12 é non-volatile (Windows x64 ABI)
    sub     rsp, 32             ; shadow space obrigatório (Windows x64 ABI)
    ; Stack alinhada a 16 bytes: push(8)+push(8)+push(8)+push(8)+raddr(8)=40+sub32=72≡0(mod16) ✓

    ; ── Entrada ─────────────────────────────────────────────────────────

    ; printf("Digite n: ")
    lea     rcx, [msg_prompt]
    call    printf

    ; scanf("%d", &var_n)
    lea     rcx, [fmt_in]
    lea     rdx, [var_n]
    call    scanf

    ; ════════════════════════════════════════════════════════════════════
    ; PROGRAMA MONOLÍTICO — apenas rótulos e saltos (sem for/while/if-else)
    ; ════════════════════════════════════════════════════════════════════

L_INIT:
    ; L1: x := n   →  rbx = n
    movsxd  rbx, dword [var_n]
    ; L2: acc := 1 →  r12 = 1
    mov     r12, 1

L_TEST:
    ; L3: if x = 0 goto L_END
    test    rbx, rbx
    jz      L_END

L_BODY:
    ; L4: acc := acc * x
    imul    r12, rbx
    ; L5: x := x - 1
    dec     rbx
    ; goto L_TEST
    jmp     L_TEST

L_END:
    ; ── Saída ───────────────────────────────────────────────────────────
    ; printf("Fatorial de %d = %lld\n", n, acc)
    lea     rcx, [fmt_out]
    movsxd  rdx, dword [var_n]  ; argumento 2: n  (→ rdx, Windows x64)
    mov     r8,  r12            ; argumento 3: acc (→ r8,  Windows x64)
    call    printf

    ; ── Epílogo ─────────────────────────────────────────────────────────
    xor     eax, eax
    add     rsp, 32
    pop     r12
    pop     rbx
    pop     rbp
    ret
