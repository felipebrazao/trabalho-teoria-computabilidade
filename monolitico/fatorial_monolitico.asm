bits 64
default rel

section .data
    msg_prompt  db  "Digite n: ", 0
    fmt_in      db  "%d", 0
    fmt_out     db  "Fatorial de %d = %lld", 10, 0

section .bss
    var_n   resd 1

section .text
    extern  printf
    extern  scanf
    global  main

main:
    push    rbp
    mov     rbp, rsp
    push    rbx
    push    r12
    sub     rsp, 32

    lea     rcx, [msg_prompt]
    call    printf

    lea     rcx, [fmt_in]
    lea     rdx, [var_n]
    call    scanf

L_INIT:
    movsxd  rbx, dword [var_n]
    mov     r12, 1

L_TEST:
    test    rbx, rbx
    jz      L_END

L_BODY:
    imul    r12, rbx
    dec     rbx
    jmp     L_TEST

L_END:
    lea     rcx, [fmt_out]
    movsxd  rdx, dword [var_n]
    mov     r8,  r12
    call    printf

    xor     eax, eax
    add     rsp, 32
    pop     r12
    pop     rbx
    pop     rbp
    ret
