# Programas, Máquinas e Equivalência — Fatorial (n!)
**Disciplina:** Teoria da Computabilidade  
**Professor:** Daniel Leal Souza  
**Turma:** CC5NA — Semestre 01/2026

---

## Integrantes da equipe

| Nome |
|------|
| Felipe Vieira Brazão e Silva |
| Andrey De Matos Gonçalves |

---

## Função implementada

**Fatorial de n** — `f(n) = n!`

- **Entrada:** inteiro `n ≥ 0`  
- **Saída:** `n! = n × (n−1) × … × 1`, com `0! = 1`  
- **Exemplos:**

| n | n! |
|---|----|
| 0 | 1  |
| 1 | 1  |
| 3 | 6  |
| 5 | 120 |
| 10 | 3628800 |

---

## Linguagens utilizadas

| Arquivo | Linguagem | Programa |
|---------|-----------|---------|
| `monolitico/fatorial_monolitico.c`   | C (gcc)              | Monolítico — usa `goto` |
| `monolitico/fatorial_monolitico.asm` | Assembly NASM x86-64 | Monolítico — bônus |
| `iterativo/FatorialIterativo.java`   | Java                 | Iterativo — usa `while` regressivo |
| `recursivo/FatorialRecursivo.java`   | Java                 | Recursivo — chamada recursiva |

---

## Organização dos arquivos

```
AtividadeComputabilidade/
├── README.md
├── monolitico/
│   ├── fatorial_monolitico.c      ← Monolítico em C com goto
│   └── fatorial_monolitico.asm    ← Monolítico em Assembly (bônus)
├── iterativo/
│   └── FatorialIterativo.java     ← Iterativo regressivo com while
└── recursivo/
    └── FatorialRecursivo.java     ← Recursivo com chamada recursiva
```

---

## Máquina de Traços

Todos os programas exibem o traço de computação automaticamente ao serem executados, no formato:

```
(rótulo,(v1,v2)) -> (rótulo,(v1,v2)) -> ...
```

Onde `v1` e `v2` representam o estado das variáveis de controle **antes** de cada instrução ser executada.

### Formato por programa

| Programa | Par exibido | Rótulos |
|----------|-------------|---------|
| Monolítico C | `(x, acc)` | L1, L2, L3, L4, L5, L6 |
| Iterativo Java | `(x, acc)` | L1, L2, L3, L4, L5, L6 |
| Recursivo Java | `(n, resultado)` | call, base, ret |

### Exemplo de saída — Iterativo / Monolítico (n=3)

```
====================================================================
  (L1,(0,0)) -> (L2,(3,0)) -> (L3,(3,1)) -> (L4,(3,1)) ->
  (L5,(3,3)) -> (L3,(2,3)) -> (L4,(2,3)) -> (L5,(2,6)) ->
  (L3,(1,6)) -> (L4,(1,6)) -> (L5,(1,6)) -> (L3,(0,6)) ->
  (L6,(0,6))

  > Resultado:  acc = 6   (|trace| = 13 passos)
====================================================================
```

### Exemplo de saída — Recursivo (n=3)

```
====================================================================
  (call,(3,0)) -> (call,(2,0)) -> (call,(1,0)) -> (call,(0,0)) ->
  (base,(0,1)) -> (ret,(1,1)) -> (ret,(2,2)) -> (ret,(3,6))

  > Resultado:  acc = 6   (|trace| = 8 passos)
====================================================================
```

---

## Equivalência forte

O iterativo e o monolítico implementam o **mesmo programa P1** (regressivo):

```
L1: x   := n
L2: acc := 1
L3: if x = 0 goto L6
L4: acc := acc * x
L5: x   := x − 1 ; goto L3
L6: HALT
```

Por isso produzem traços **idênticos** passo a passo → são **fortemente equivalentes**.

O recursivo computa a mesma função `n!`, mas por um mecanismo diferente (pilha de chamadas). Seus rótulos (`call`, `base`, `ret`) e sua sequência de estados são estruturalmente incompatíveis com L1–L6. Por isso **não é fortemente equivalente** ao iterativo nem ao monolítico, mesmo calculando o mesmo resultado.

> Equivalência de função ≠ equivalência forte.

---

## Instruções de compilação e execução

### Pré-requisitos

| Ferramenta | Versão mínima | Download |
|------------|--------------|---------|
| GCC (MinGW no Windows) | 9+ | https://www.mingw-w64.org |
| JDK | 11+ | https://adoptium.net |
| NASM (apenas para o .asm) | 2.15+ | https://www.nasm.us |

---

### 1. Programa Monolítico em C

```bash
# Compilar
gcc monolitico/fatorial_monolitico.c -o fatorial_monolitico

# Executar
./fatorial_monolitico          # Linux / macOS
.\fatorial_monolitico.exe      # Windows PowerShell
```

---

### 2. Programa Monolítico em Assembly (bônus)

**Windows (NASM + MinGW):**
```bash
nasm -f win64 monolitico/fatorial_monolitico.asm -o fatorial_mono.obj
gcc  fatorial_mono.obj -o fatorial_mono.exe
.\fatorial_mono.exe
```

**Linux (NASM + GCC):**
```bash
nasm -f elf64 monolitico/fatorial_monolitico.asm -o fatorial_mono.o
gcc  fatorial_mono.o  -o fatorial_mono -no-pie
./fatorial_mono
```

---

### 3. Programa Iterativo em Java

```bash
# Compilar
javac iterativo/FatorialIterativo.java

# Executar
java -cp iterativo FatorialIterativo
```

---

### 4. Programa Recursivo em Java

```bash
# Compilar
javac recursivo/FatorialRecursivo.java

# Executar
java -cp recursivo FatorialRecursivo
```

---

## Descrição dos programas

### Monolítico (C e Assembly)
Controle de fluxo realizado exclusivamente por rótulos e saltos explícitos (`goto` em C, `jmp`/`jz` em Assembly). Não há laços nem estruturas condicionais em bloco. Os rótulos L1–L6 correspondem diretamente às instruções da máquina de traços.

### Iterativo (Java)
Implementa o mesmo programa P1 regressivo usando `while`. O contador `x` decrementa de `n` até `0`, espelhando exatamente a sequência L1–L6 do monolítico. Traço idêntico ao monolítico.

### Recursivo (Java)
Expressa o fatorial pela recorrência `fatorial(n) = n × fatorial(n−1)`, com caso-base `fatorial(0) = 1`. O traço registra três momentos: a descida (`call`), o caso-base (`base`) e a subida com resultado parcial (`ret`).

---

## Documentação de uso de Inteligência Artificial

Este trabalho utilizou **GitHub Copilot (Claude Sonnet 4.6)** como ferramenta de apoio.

| Finalidade | Uso |
|------------|-----|
| Geração do código-fonte | Todos os arquivos de código foram gerados pelos alunos com apoio de revisão de IA |
| Estruturação do repositório | Organização de pastas e README |
| Implementação da Máquina de Traços | Lógica de trace embutida em cada programa e formato de saída |

**Revisão realizada pela equipe:**
- Verificação da corretude dos rótulos (L1–L6) e sua correspondência entre C, Assembly e Java
- Validação das saídas da máquina de traços com exemplos manuais (n=3, n=4)
- Conferência do alinhamento de stack e convenção de chamada no Assembly x64


---

## Organização dos arquivos

```
AtividadeComputabilidade/
├── README.md
├── monolitico/
│   ├── fatorial_monolitico.c      ← Monolítico em C com goto
│   └── fatorial_monolitico.asm    ← Monolítico em Assembly (bônus)
├── iterativo/
│   └── FatorialIterativo.java     ← Iterativo com for
├── recursivo/
│   └── FatorialRecursivo.java     ← Recursivo com chamada recursiva
└── maquina_tracos/
    └── maquina_tracos.py          ← Simulador da Máquina de Traços
```

---

## Instruções de compilação e execução

### Pré-requisitos

| Ferramenta | Versão mínima | Download |
|------------|--------------|---------|
| GCC (MinGW no Windows) | 9+ | https://www.mingw-w64.org |
| JDK | 11+ | https://adoptium.net |
| Python | 3.8+ | https://www.python.org |
| NASM (apenas para o .asm) | 2.15+ | https://www.nasm.us |

---

### 1. Programa Monolítico em C

```bash
# Compilar
gcc monolitico/fatorial_monolitico.c -o fatorial_monolitico

# Executar
./fatorial_monolitico          # Linux / macOS
.\fatorial_monolitico.exe      # Windows PowerShell
```

---

### 2. Programa Monolítico em Assembly (bônus)

**Windows (NASM + MinGW):**
```bash
nasm -f win64 monolitico/fatorial_monolitico.asm -o fatorial_mono.obj
gcc  fatorial_mono.obj -o fatorial_mono.exe
.\fatorial_mono.exe
```

**Linux (NASM + GCC):**
```bash
nasm -f elf64 monolitico/fatorial_monolitico.asm -o fatorial_mono.o
gcc  fatorial_mono.o  -o fatorial_mono -no-pie
./fatorial_mono
```

---

### 3. Programa Iterativo em Java

```bash
# Compilar
javac iterativo/FatorialIterativo.java -d iterativo/

# Executar
java -cp iterativo FatorialIterativo
```

---

### 4. Programa Recursivo em Java

```bash
# Compilar
javac recursivo/FatorialRecursivo.java -d recursivo/

# Executar
java -cp recursivo FatorialRecursivo
```

---

### 5. Máquina de Traços (Python)

```bash
python maquina_tracos/maquina_tracos.py
# ou
python3 maquina_tracos/maquina_tracos.py
```

Recomenda-se digitar `n = 3` para visualizar os traços completos.

---

## Descrição dos programas

### Monolítico
O programa monolítico é definido por instruções rotuladas e saltos explícitos (`goto` em C, `jmp`/`jz` em Assembly). **Não há laços nem estruturas condicionais em bloco.** Toda a lógica de controle é expressa pelos rótulos `L1`–`L6` e pelas instruções de desvio, o que o enquadra no modelo monolítico conforme Diverio & Menezes.

Instruções normalizadas:
```
L1: x   := n
L2: acc := 1
L3: if x = 0 goto L6
L4: acc := acc * x
L5: x   := x − 1 ; goto L3
L6: HALT
```

### Iterativo
O programa iterativo utiliza a estrutura `for (int i = n; i > 0; i--)` de forma explícita. A contagem regressiva espelha a mesma ordem de multiplicação do monolítico (n × (n−1) × … × 1), produzindo traços idênticos quando normalizado.

### Recursivo
O programa recursivo expressa o fatorial pela equação de recorrência:
- **Condição-base:** `fatorial(0) = 1`
- **Caso recursivo:** `fatorial(n) = n × fatorial(n − 1)`

A pilha de chamadas implementa implicitamente a decomposição do problema.

---

## Máquina de Traços — resumo

O script `maquina_tracos.py` simula dois programas:

| Programa | Descrição |
|----------|-----------|
| **P1** (regressivo) | Conta de `n` down-to `0` — normalização do monolítico C e do iterativo Java |
| **P2** (progressivo) | Conta de `1` até `n` — versão alternativa |

**Equivalência forte (Caso 1):** P1_monolítico vs P1_iterativo produzem traços **idênticos** passo a passo → são fortemente equivalentes.

**Não-equivalência (Caso 2):** P1 vs P2 divergem já no **passo 2** (variável `x=n` vs `i=1`), embora ambos calculem `n!` → não são fortemente equivalentes.

---

## Documentação de uso de Inteligência Artificial

Este trabalho utilizou **GitHub Copilot (Claude Sonnet 4.6)** como ferramenta de apoio.

| Finalidade | Uso |
|------------|-----|
| Geração do código-fonte | Todos os 5 arquivos de código foram gerados pelos alunos, com apoio de revisão de IA |
| Estruturação do repositório | Organização de pastas e README |
| Modelagem da Máquina de Traços | Lógica de simulação e formato de saída |

**Revisão realizada pela equipe:**
- Verificação da corretude dos rótulos (L1–L6) e sua correspondência entre C, Assembly e Python
- Validação da saída da Máquina de Traços com exemplos manuais (n=3)
- Conferência do alinhamento de stack e convenção de chamada no Assembly x64

---

## Referências

- DIVERIO, T. A.; MENEZES, P. F. B. *Teoria da Computação: máquinas universais e computabilidade*. Porto Alegre: Bookman, 2011.
- Slides da disciplina — Prof. Daniel Leal Souza.
