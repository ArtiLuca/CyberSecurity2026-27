## Exercises

### Program 1 — Hello World

```c
#include <stdio.h>

int main() {
    printf("Hello, World!");
    return 0;
}
```

I compiled the program with `gcc prog1.c -o prog1`. The optional `-g` flag includes debugging information, allowing GDB to associate compiled instructions with source lines, variable names and types.

Running `gdb ./prog1` followed by `disassemble main` produced:

```asm
0x1139 <+0>:     push   rbp
0x113a <+1>:     mov    rbp,rsp
0x113d <+4>:     lea    rax,[rip+0xec0]    # 0x2004
0x1144 <+11>:    mov    rdi,rax
0x1147 <+14>:    mov    eax,0x0
0x114c <+19>:    call   0x1030 <printf@plt>
0x1151 <+24>:    mov    eax,0x0
0x1156 <+29>:    pop    rbp
0x1157 <+30>:    ret
```

**Analysis**

1. **Stack frame creation**

   ```asm
   push rbp
   mov  rbp,rsp
   ```

   The previous base pointer is saved on the stack, and the address held in `rsp` is copied into `rbp`, establishing the frame pointer for `main`.

2. **Address calculation and argument passing**

   ```asm
   lea rax,[rip+0xec0]
   mov rdi,rax
   ```

   `lea` calculates the address of the string using RIP-relative addressing and stores it in the 64-bit register `rax`. The calculation uses the address of the following instruction:

   `0x1144 + 0xec0 = 0x2004`

   The calculated address is then copied into `rdi`, which holds the first integer/pointer argument under the System V AMD64 calling convention.

   Note that `rax` and `rdi` contain the **address of the string**, not the string itself.

3. **Function call**

   ```asm
   mov  eax,0x0
   call 0x1030 <printf@plt>
   ```

   Writing zero to `eax` also clears the upper 32 bits of `rax`.

   In this context, zero indicates that no vector registers are being used for the variadic `printf()` call.

   `printf@plt` refers to an entry in the **Procedure Linkage Table (PLT)**, which facilitates calls to dynamically linked functions.

4. **Return value and stack frame restoration**

   ```asm
   mov eax,0x0
   pop rbp
   ret
   ```

   The second `mov eax,0x0` corresponds to `return 0` in C. The previous frame pointer is restored with `pop rbp`, and `ret` returns execution to the caller.

**Verification using GDB**

Using `x/s 0x2004` displayed `"Hello, World!"`.

I also used `start` and `ni` to follow the execution of the program. After the `lea` instruction executed, I used `x/s $rax`, which displayed the same string, confirming that `rax` contained its address.

Note: addresses displayed before execution may differ from actual runtime addresses, depending on how the executable is loaded.

**New concepts encountered:**

- Stack frame creation and restoration.
- RIP-relative addressing.
- Passing function arguments through registers.
- Function return values.
- Examining strings in memory with GDB.

---

### Program 2 — Arithmetic and local variables

```c
#include <stdio.h>

int main() {
    int a = 5;
    int b = a + 10;
    int c = b * 2;
    printf("Result: %d\n", c);
    return 0;
}
```

I compiled the program using `gcc prog2.c -o prog2` and inspected it using GDB.

```asm
0x1139 <+0>:     push   rbp
0x113a <+1>:     mov    rbp,rsp
0x113d <+4>:     sub    rsp,0x10
0x1141 <+8>:     mov    DWORD PTR [rbp-0x4],0x5
0x1148 <+15>:    mov    eax,DWORD PTR [rbp-0x4]
0x114b <+18>:    add    eax,0xa
0x114e <+21>:    mov    DWORD PTR [rbp-0x8],eax
0x1151 <+24>:    mov    eax,DWORD PTR [rbp-0x8]
0x1154 <+27>:    add    eax,eax
0x1156 <+29>:    mov    DWORD PTR [rbp-0xc],eax
0x1159 <+32>:    mov    eax,DWORD PTR [rbp-0xc]
0x115c <+35>:    lea    rdx,[rip+0xea1]    # 0x2004
0x1163 <+42>:    mov    esi,eax
0x1165 <+44>:    mov    rdi,rdx
0x1168 <+47>:    mov    eax,0x0
0x116d <+52>:    call   0x1030 <printf@plt>
0x1172 <+57>:    mov    eax,0x0
0x1177 <+62>:    leave
0x1178 <+63>:    ret
```

**Analysis**

1. **Stack space allocation**

   ```asm
   push rbp
   mov  rbp,rsp
   sub  rsp,0x10
   ```

   As in Program 1, the first two instructions establish the stack frame.

   The `sub` instruction decreases the stack pointer by `0x10` (16 decimal), allocating space for local variables. Three integers require 12 bytes, with the additional space consistent with stack alignment.

   The three local variables can be identified through their offsets relative to `rbp`:

   | Variable | Memory location | Size | Final value |
   |---|---|---|---|
   | `a` | `[rbp-0x4]` | 4 bytes | 5 |
   | `b` | `[rbp-0x8]` | 4 bytes | 15 |
   | `c` | `[rbp-0xc]` | 4 bytes | 30 |

   `DWORD PTR` specifies a 32-bit (4-byte) memory operand, rather than a variable declaration.

2. **Variable initialization**

   ```asm
   mov DWORD PTR [rbp-0x4],0x5
   ```

   Stores the value `5` in the memory location corresponding to `a`.

   Equivalent C: `int a = 5;`

3. **Addition**

   ```asm
   mov eax,DWORD PTR [rbp-0x4]
   add eax,0xa
   mov DWORD PTR [rbp-0x8],eax
   ```

   Loads the value of `a` into `eax`, adds `0xa` (decimal 10), and stores the result in the memory location corresponding to `b`.

   Equivalent C: `int b = a + 10;`

4. **Multiplication**

   ```asm
   mov eax,DWORD PTR [rbp-0x8]
   add eax,eax
   mov DWORD PTR [rbp-0xc],eax
   ```

   Loads the value of `b` into `eax`, adds it to itself (effectively multiplying by two), and stores the result in the memory location corresponding to `c`.

   Equivalent C: `int c = b * 2;`

   **Observation:** Multiplication does not necessarily require a multiplication instruction.

5. **Function arguments and output**

   ```asm
   mov eax,DWORD PTR [rbp-0xc]
   lea rdx,[rip+0xea1]
   mov esi,eax
   mov rdi,rdx
   mov eax,0x0
   call 0x1030 <printf@plt>
   ```

   The value of `c` is loaded into `eax`, and the address of the format string is calculated using `lea` and stored in `rdx`.

   Using `x/s 0x2004` displayed `"Result: %d\n"`, confirming that the string was the format string for `printf()`.

   The two arguments are passed through the following registers:

   | Argument | Register | Contents |
   |---|---|---|
   | First | `rdi` | Address of `"Result: %d\n"` |
   | Second | `esi` (lower 32 bits of `rsi`) | Value of `c` (30) |

   Equivalent C: `printf("Result: %d\n", c);`

6. **Function return**

   ```asm
   mov eax,0x0
   leave
   ret
   ```

   As in Program 1, `eax` is cleared to implement `return 0`.

   The `leave` instruction restores the stack frame and is essentially equivalent to:

   ```asm
   mov rsp,rbp
   pop rbp
   ```

   Finally, `ret` returns execution to the caller.

**New concepts encountered:**

- Stack space allocation using `sub rsp`.
- Identifying local variables through frame-pointer-relative offsets.
- Memory operand sizes (`DWORD PTR`).
- Reconstructing arithmetic expressions.
- Passing multiple function arguments.
- Stack frame restoration using `leave`.

---

### Main takeaways — Programs 1 and 2

| Assembly concept | High-level meaning |
|---|---|
| `push rbp` / `mov rbp,rsp` | Stack frame creation |
| `sub rsp,...` | Stack space allocation |
| `DWORD PTR [rbp-...]` | Accessing a 4-byte local variable |
| `lea` | Address calculation |
| `mov` | Copying values or addresses |
| `add` | Arithmetic computation |
| `rdi`, `rsi` | First two integer/pointer argument registers |
| `eax` | Common 32-bit integer return register |
| `call` | Function invocation |
| `leave` / `ret` | Stack frame restoration and function return |

---

### Program 2B — Mini Test: Reconstructing an unfamiliar program

I compiled `mystery.c` without inspecting the source code, then used GDB to reconstruct the program's behavior.

```asm
0x1149 <+0>:     push   rbp
0x114a <+1>:     mov    rbp,rsp
0x114d <+4>:     sub    rsp,0x10
0x1151 <+8>:     lea    rax,[rip+0xeac]    # 0x2004
0x1158 <+15>:    mov    rdi,rax
0x115b <+18>:    call   0x1030 <puts@plt>
0x1160 <+23>:    mov    DWORD PTR [rbp-0x4],0xc
0x1167 <+30>:    mov    eax,DWORD PTR [rbp-0x4]
0x116a <+33>:    sub    eax,0x4
0x116d <+36>:    mov    DWORD PTR [rbp-0x8],eax
0x1170 <+39>:    mov    eax,DWORD PTR [rbp-0x8]
0x1173 <+42>:    add    eax,eax
0x1175 <+44>:    add    eax,0x3
0x1178 <+47>:    mov    DWORD PTR [rbp-0xc],eax
0x117b <+50>:    mov    eax,DWORD PTR [rbp-0xc]
0x117e <+53>:    lea    rdx,[rip+0xe97]    # 0x201c
0x1185 <+60>:    mov    esi,eax
0x1187 <+62>:    mov    rdi,rdx
0x118a <+65>:    mov    eax,0x0
0x118f <+70>:    call   0x1040 <printf@plt>
0x1194 <+75>:    mov    eax,0x0
0x1199 <+80>:    leave
0x119a <+81>:    ret
```

**Analysis**

1. **Initial hypothesis:** Examining the two string addresses with `x/s 0x2004` and `x/s 0x201c` revealed `"Starting calculation..."` and `"Final value: %d\n"`. The format specifier and 32-bit memory operations suggested integer arithmetic involving three local variables.

2. **Arithmetic:** After setting a breakpoint at `main`, I stepped through the instructions with `ni` and checked the intermediate results. I identified the following C operations:

   | Instructions / memory location | Inferred C expression | Observed value |
   |---|---|---:|
   | Store `0xc` at `[rbp-0x4]` | `int a = 12;` | 12 |
   | Load `a`, subtract `0x4`, store at `[rbp-0x8]` | `int b = a - 4;` | 8 |
   | Load `b`, double it with `add eax,eax`, add `0x3`, store at `[rbp-0xc]` | `int c = b * 2 + 3;` | 19 |

   I verified these values by examining the corresponding memory locations with GDB and inspecting `eax`. The intermediate value after doubling was 16, before adding 3.

3. **Output:** The first call is to `puts()`. The final `printf()` receives the address of the format string in `rdi` and the value 19 in `esi`. I therefore expected the final line to be `Final value: 19`, which running the program confirmed.

**Important discoveries**

- RIP-relative addressing uses the address of the instruction **after** the current instruction. For the second `lea`, the calculation is `0x1185 + 0xe97 = 0x201c`, not `0x117e + 0xe97`.
- My manual examination using `x/d $rip+0xe97` returned 105. If I was paused at the start of the `lea`, the resulting address was seven bytes before the intended format string, within the first string. Decimal 105 corresponds to ASCII `i`; the interpretation also depends on the selected examination size.
- After checking the original source, I realized that the compiler had replaced the first simple `printf()` (a constant string ending in a newline) with `puts()`. Equivalent behavior does not imply identical source code.

**Original C source (revealed after analysis)**

```c
#include <stdio.h>

int main() {
    printf("Starting calculation...\n");
    int x = 12;
    int y = x - 4;
    int z = y * 2 + 3;
    printf("Final value: %d\n", z);
    return 0;
}
```

My reconstructed logic matched the source. My first written approximation omitted the initial newline and the final integer argument, although I correctly identified the intended value. The recorded output began with `tarting`; I did not verify whether the missing `S` was a transcription error.

---

### Program 3 — Helper function and return values

I again compiled the program without inspecting the C source. After starting GDB at `main`, I examined the disassembly of both `main` and the function it called, `compute`.

**Disassembly of `main`**

```asm
0x555555555155 <+0>:     push   rbp
0x555555555156 <+1>:     mov    rbp,rsp
0x555555555159 <+4>:     sub    rsp,0x10
0x55555555515d <+8>:     mov    esi,0x3
0x555555555162 <+13>:    mov    edi,0x7
0x555555555167 <+18>:    call   0x555555555139 <compute>
0x55555555516c <+23>:    mov    DWORD PTR [rbp-0x4],eax
0x55555555516f <+26>:    mov    eax,DWORD PTR [rbp-0x4]
0x555555555172 <+29>:    lea    rdx,[rip+0xe8b]    # 0x555555556004
0x555555555179 <+36>:    mov    esi,eax
0x55555555517b <+38>:    mov    rdi,rdx
0x55555555517e <+41>:    mov    eax,0x0
0x555555555183 <+46>:    call   0x555555555030 <printf@plt>
0x555555555188 <+51>:    mov    eax,0x0
0x55555555518d <+56>:    leave
0x55555555518e <+57>:    ret
```

**Disassembly of `compute`**

```asm
0x555555555139 <+0>:     push   rbp
0x55555555513a <+1>:     mov    rbp,rsp
0x55555555513d <+4>:     mov    DWORD PTR [rbp-0x14],edi
0x555555555140 <+7>:     mov    DWORD PTR [rbp-0x18],esi
0x555555555143 <+10>:    mov    edx,DWORD PTR [rbp-0x14]
0x555555555146 <+13>:    mov    eax,DWORD PTR [rbp-0x18]
0x555555555149 <+16>:    add    eax,edx
0x55555555514b <+18>:    add    eax,eax
0x55555555514d <+20>:    mov    DWORD PTR [rbp-0x4],eax
0x555555555150 <+23>:    mov    eax,DWORD PTR [rbp-0x4]
0x555555555153 <+26>:    pop    rbp
0x555555555154 <+27>:    ret
```

**Analysis**

1. **Calling the helper function:** `main` places 7 in `edi` (first integer argument) and 3 in `esi` (second integer argument), then calls `compute`. The order in which the argument registers are initialized does not determine the argument positions. I inferred a call equivalent to `compute(7, 3)`.

2. **Inside `compute`:** The two arguments are saved at `[rbp-0x14]` and `[rbp-0x18]`, then loaded into `edx` and `eax`, respectively. The two additions compute `(7 + 3) * 2 = 20`. The result is stored in a local variable and then loaded into `eax`.

3. **Returning to `main`:** The result is passed back through `eax`, not through `pop rbp`. The latter restores the caller's frame pointer, and `ret` transfers control back to the caller. Stepping over the call with `ni` and inspecting `eax` confirmed the returned value of 20.

4. **Printing the result:** In `main`, the return value is saved in a local variable. Examining `0x555555556004` with `x/s` revealed `"Answer: %d\n"`. The format string's address is passed in `rdi` and the returned value in `esi`. I predicted `Answer: 20`, which the program confirmed.

**Original C source (revealed after analysis)**

```c
#include <stdio.h>

int compute(int x, int y) {
    int z = (x + y) * 2;
    return z;
}

int main() {
    int res = compute(7, 3);
    printf("Answer: %d\n", res);
    return 0;
}
```

My reconstruction was functionally equivalent. I had initially imagined separate local variables for the arguments in `main`; the actual source passed the constants directly.

**New concepts encountered**

- Following execution across separate functions.
- Distinguishing argument registers from local variable storage.
- Recognizing an integer return value in `eax`.
- Recognizing that `pop rbp` restores the frame pointer, while `ret` returns control.
- The absence of `sub rsp,...` in `compute` is consistent with the compiler using the System V AMD64 red zone for a leaf function.

---

### Program 2 ALT — User Input, Helper Function & Conditional Branching

I decided to take the professor's advice and look at how an `if/else` condition would appear in assembly. I wrote the C source code around 3 AM very quickly so that I would not remember much of it the following day.

I kept getting interactive pagination prompts in GDB, so I ran:

```bash
gdb -ex "set pagination off" prog2_alt
```

This disables pagination in GDB's output.

I then used `disassemble main`:

```bash
Dump of assembler code for function main:
   0x000055555555515e <+0>:     push   rbp
   0x000055555555515f <+1>:     mov    rbp,rsp
   0x0000555555555162 <+4>:     sub    rsp,0x10
=> 0x0000555555555166 <+8>:     lea    rax,[rip+0xe97]        # 0x555555556004
   0x000055555555516d <+15>:    mov    rdi,rax
   0x0000555555555170 <+18>:    mov    eax,0x0
   0x0000555555555175 <+23>:    call   0x555555555030 <printf@plt>
   0x000055555555517a <+28>:    lea    rax,[rbp-0x4]
   0x000055555555517e <+32>:    lea    rdx,[rip+0xe98]        # 0x55555555601d
   0x0000555555555185 <+39>:    mov    rsi,rax
   0x0000555555555188 <+42>:    mov    rdi,rdx
   0x000055555555518b <+45>:    mov    eax,0x0
   0x0000555555555190 <+50>:    call   0x555555555040 <__isoc23_scanf@plt>
   0x0000555555555195 <+55>:    mov    eax,DWORD PTR [rbp-0x4]
   0x0000555555555198 <+58>:    test   eax,eax
   0x000055555555519a <+60>:    jg     0x5555555551b7 <main+89>
   0x000055555555519c <+62>:    lea    rax,[rip+0xe7d]        # 0x555555556020
   0x00005555555551a3 <+69>:    mov    rdi,rax
   0x00005555555551a6 <+72>:    mov    eax,0x0
   0x00005555555551ab <+77>:    call   0x555555555030 <printf@plt>
   0x00005555555551b0 <+82>:    mov    eax,0x0
   0x00005555555551b5 <+87>:    jmp    0x5555555551fe <main+160>
   0x00005555555551b7 <+89>:    mov    eax,DWORD PTR [rbp-0x4]
   0x00005555555551ba <+92>:    mov    edi,eax
   0x00005555555551bc <+94>:    call   0x555555555149 <isEven>
   0x00005555555551c1 <+99>:    test   al,al
   0x00005555555551c3 <+101>:   je     0x5555555551e0 <main+130>
   0x00005555555551c5 <+103>:   mov    eax,DWORD PTR [rbp-0x4]
   0x00005555555551c8 <+106>:   lea    rdx,[rip+0xe6c]        # 0x55555555603b
   0x00005555555551cf <+113>:   mov    esi,eax
   0x00005555555551d1 <+115>:   mov    rdi,rdx
   0x00005555555551d4 <+118>:   mov    eax,0x0
   0x00005555555551d9 <+123>:   call   0x555555555030 <printf@plt>
   0x00005555555551de <+128>:   jmp    0x5555555551f9 <main+155>
   0x00005555555551e0 <+130>:   mov    eax,DWORD PTR [rbp-0x4]
   0x00005555555551e3 <+133>:   lea    rdx,[rip+0xe5e]        # 0x555555556048
   0x00005555555551ea <+140>:   mov    esi,eax
   0x00005555555551ec <+142>:   mov    rdi,rdx
   0x00005555555551ef <+145>:   mov    eax,0x0
   0x00005555555551f4 <+150>:   call   0x555555555030 <printf@plt>
   0x00005555555551f9 <+155>:   mov    eax,0x0
   0x00005555555551fe <+160>:   leave
   0x00005555555551ff <+161>:   ret
End of assembler dump.
```

At first glance, the program contains calls to `printf`, `scanf` and a helper function called `isEven`.

The symbol `__isoc23_scanf@plt` refers to a C23-compatible implementation of `scanf` provided by the C library.

#### Block 1 — Printing a message and reading user input (`main+0` to `main+50`)

As in previous exercises, the function first sets up its stack frame.

`sub rsp,0x10` reserves 16 bytes (`0x10` in hexadecimal) on the stack.

The instruction:

```bash
lea rax,[rip+0xe97]
```

computes an effective address and stores that address in `rax`. Using the address given in the comment:

```bash
x/s 0x555555556004
```

displays **"Input positive integer: "**.

The address is then moved from `rax` into `rdi`, the first function argument, followed by the call to `printf`.

This is probably equivalent to:

```c
printf("Input positive integer: ");
```

The next instructions prepare the arguments for `scanf`:

```bash
lea    rax,[rbp-0x4]
lea    rdx,[rip+0xe98]
mov    rsi,rax
mov    rdi,rdx
mov    eax,0x0
call   __isoc23_scanf@plt
```

Using `x/s 0x55555555601d` displays **"%d"**.

The first argument (`rdi`) therefore contains the address of the format string, while the second argument (`rsi`) contains the address of a local variable at `[rbp-0x4]`.

Importantly, `lea rax,[rbp-0x4]` does not read the integer itself. It computes its address. The address occupies 64 bits, whereas the integer it points to occupies 32 bits.

This is likely equivalent to:

```c
int x;
scanf("%d", &x);
```

Unlike `printf`, which receives the value of an integer, `scanf` needs its address so that it can modify the variable in memory.

The instruction `mov eax,0x0` before these variadic function calls indicates that no vector registers are being used to pass arguments, following the System V calling convention.

#### Block 2 — Input validation and early return (`main+55` to `main+94`)

After calling `scanf`, the program retrieves the integer from memory:

```bash
mov    eax,DWORD PTR [rbp-0x4]
test   eax,eax
jg     main+89
```

The `mov` reads the 32-bit value stored at `[rbp-0x4]` into `eax`.

The `test eax,eax` instruction performs a bitwise AND of `eax` with itself, updates the relevant FLAGS and discards the result.

In this context, it allows the program to determine whether the integer is zero, positive or negative.

The conditional jump `jg` means **jump if signed greater than**. Following this particular `test`, the jump is taken if the value is greater than zero.

Using:

```bash
x/s 0x555555556020
```

displays **"Invalid input. Quitting..."**.

I can therefore identify two possible execution paths:

- If `x > 0`, `jg` is taken and execution continues at `main+89`.
- If `x <= 0`, execution falls through to the next instructions, prints the error message, sets `eax` to zero and performs an unconditional jump to `main+160`, where the function returns.

The compiler has arranged the conditional jump to skip the invalid-input block when the input is valid. The condition in the assembly can therefore be expressed as the opposite of the condition in the original C source code.

I would reconstruct this as:

```c
if (x <= 0) {
    printf("Invalid input. Quitting...");
    return 0;
}
```

If the input is positive, its value is loaded into `eax`, moved to `edi` as the first integer argument and passed to the function `isEven`.

```bash
mov    eax,DWORD PTR [rbp-0x4]
mov    edi,eax
call   isEven
```

#### Block 3 — Helper function `isEven`

I then used `disassemble isEven`:

```bash
0x0000555555555149 <+0>:     push   rbp
0x000055555555514a <+1>:     mov    rbp,rsp
0x000055555555514d <+4>:     mov    DWORD PTR [rbp-0x4],edi
0x0000555555555150 <+7>:     mov    eax,DWORD PTR [rbp-0x4]
0x0000555555555153 <+10>:    and    eax,0x1
0x0000555555555156 <+13>:    and    eax,0x1
0x0000555555555159 <+16>:    xor    eax,0x1
0x000055555555515c <+19>:    pop    rbp
0x000055555555515d <+20>:    ret
```

The helper function receives a 32-bit integer in `edi`, stores it in a local variable and then loads its value into `eax`.

The interesting operations are:

```bash
and    eax,0x1
and    eax,0x1
xor    eax,0x1
```

The first `and` performs a bitwise AND between the integer in `eax` and the immediate value `1`.

Although `1` is a small numerical value, the operation on `eax` is 32-bit. The AND isolates the least significant bit of the integer.

For example:

| Decimal value | Binary representation | `x & 1` |
|---|---|---|
| 6 | `00000110` | 0 |
| 7 | `00000111` | 1 |

An even number has its least significant bit set to 0, while an odd number has it set to 1.

The second `and eax,0x1` is mathematically redundant since the previous operation already reduced the value to either 0 or 1. It is likely an artifact of compiler code generation, possibly related to boolean normalization.

Finally, `xor eax,0x1` flips that bit:

- If the integer is even: `0 XOR 1 = 1` (true).
- If the integer is odd: `1 XOR 1 = 0` (false).

The result is returned to `main` through the return-value register.

Given the function's name and behaviour, I would reconstruct it as:

```c
bool isEven(int value) {
    return (value % 2 == 0);
}
```

The compiler can use bitwise operations instead of a division or modulo instruction because they are sufficient to determine whether an integer is even.

#### Block 4 — Boolean return value and if/else (`main+99` to `main+161`)

Returning to `main`, the following instructions appear:

```bash
test   al,al
je     main+130
```

`al` refers to the lowest 8 bits of `rax`.

Since the helper function returns a boolean value, examining the lowest byte is sufficient in this case.

The `test al,al` instruction updates FLAGS according to the returned value.

The conditional jump `je` (also known as `jz`) is taken when the Zero Flag (`ZF`) is set.

| Return value from `isEven` | ZF | `je` |
|---|---|---|
| 0 (false, odd) | 1 | Taken |
| 1 (true, even) | 0 | Not taken |

This means that if `isEven` returns false, execution jumps to `main+130`. Otherwise, execution continues directly into the next block.

The two branches load different format strings but use the same integer as the second argument to `printf`.

Based on the program's control flow and the original source code, the expected correspondence is:

| Address | Expected format string |
|---|---|
| `0x55555555603b` | `"%d is even.\n"` |
| `0x555555556048` | `"%d is odd.\n"` |

**Note to self:** I originally recorded these two strings in the opposite order. The assembly and the confirmed source code suggest that I accidentally swapped them when taking notes. Verify the addresses again using `x/s`.

After printing the appropriate message, execution converges at the end of `main`, returning zero.

#### My reconstruction

Based on the assembly, I reconstructed the program as something like:

```c
bool isEven(int value) {
    return (value % 2 == 0);
}

int main() {
    int value;

    printf("Input positive integer: ");
    scanf("%d", &value);

    if (value <= 0) {
        printf("Invalid input. Quitting...");
        return 0;
    }

    if (isEven(value)) {
        printf("%d is even.\n", value);
    }
    else {
        printf("%d is odd.\n", value);
    }

    return 0;
}
```

For example, if the user inputs `7`, I would expect the output to be:

```text
7 is odd.
```

I ran the program, and this was indeed the output for the value `7`.

#### Actual C source code

I then inspected the original C source code and confirmed that my reconstruction was very close:

```c
#include <stdio.h>

bool isEven(int x) {
    return (x % 2 == 0);
}

int main() {

    int x;
    printf("Input positive integer: ");
    scanf("%d", &x);
    if (x <= 0) {
        printf("Invalid input. Quitting...");
        return 0;
    }

    if (isEven(x)) {
        printf("%d is even.\n", x);
    }
    else {
        printf("%d is odd.\n", x);
    }

    return 0;
}
```

#### New concepts encountered

- Passing a variable's address rather than its value.
- Recognizing `scanf` and its arguments.
- Bitwise AND and XOR.
- Using the least significant bit to determine parity.
- `test` and conditional jumps.
- Boolean return values in `al`.
- Recognizing `if/else` branches.
- Recognizing an early return from a function.


### Program 3 ALT — Arithmetic and Conditional Branching

I probably started with the harder exercise, since this next one seems to contain only a `main` function.

Using `disassemble main`:

```bash
Dump of assembler code for function main:
   0x0000555555555149 <+0>:     push   rbp
   0x000055555555514a <+1>:     mov    rbp,rsp
   0x000055555555514d <+4>:     sub    rsp,0x10
=> 0x0000555555555151 <+8>:     lea    rax,[rip+0xeac]        # 0x555555556004
   0x0000555555555158 <+15>:    mov    rdi,rax
   0x000055555555515b <+18>:    call   0x555555555030 <puts@plt>
   0x0000555555555160 <+23>:    mov    DWORD PTR [rbp-0x4],0xc
   0x0000555555555167 <+30>:    mov    eax,DWORD PTR [rbp-0x4]
   0x000055555555516a <+33>:    sub    eax,0x4
   0x000055555555516d <+36>:    mov    DWORD PTR [rbp-0x8],eax
   0x0000555555555170 <+39>:    mov    eax,DWORD PTR [rbp-0x8]
   0x0000555555555173 <+42>:    add    eax,eax
   0x0000555555555175 <+44>:    add    eax,0x3
   0x0000555555555178 <+47>:    mov    DWORD PTR [rbp-0xc],eax
   0x000055555555517b <+50>:    mov    eax,DWORD PTR [rbp-0xc]
   0x000055555555517e <+53>:    and    eax,0x1
   0x0000555555555181 <+56>:    test   eax,eax
   0x0000555555555183 <+58>:    jne    0x5555555551a0 <main+87>
   0x0000555555555185 <+60>:    mov    eax,DWORD PTR [rbp-0xc]
   0x0000555555555188 <+63>:    lea    rdx,[rip+0xe8d]        # 0x55555555601c
   0x000055555555518f <+70>:    mov    esi,eax
   0x0000555555555191 <+72>:    mov    rdi,rdx
   0x0000555555555194 <+75>:    mov    eax,0x0
   0x0000555555555199 <+80>:    call   0x555555555040 <printf@plt>
   0x000055555555519e <+85>:    jmp    0x5555555551b9 <main+112>
   0x00005555555551a0 <+87>:    mov    eax,DWORD PTR [rbp-0xc]
   0x00005555555551a3 <+90>:    lea    rdx,[rip+0xe83]        # 0x55555555602d
   0x00005555555551aa <+97>:    mov    esi,eax
   0x00005555555551ac <+99>:    mov    rdi,rdx
   0x00005555555551af <+102>:   mov    eax,0x0
   0x00005555555551b4 <+107>:   call   0x555555555040 <printf@plt>
   0x00005555555551b9 <+112>:   mov    eax,0x0
   0x00005555555551be <+117>:   leave
   0x00005555555551bf <+118>:   ret
End of assembler dump.
```

Using `x/s 0x555555556004` displays **"Starting calculation..."**, and I remembered that this is a slightly modified version of the previous arithmetic exercise.

I decided once again to divide it into blocks.

#### Block 1 — Arithmetic operations (`main+0` to `main+50`)

To keep it short, the address of the initial string is loaded into `rax`, then moved into `rdi` and passed as an argument to `puts`.

As seen previously, the compiler can replace a simple `printf` call with `puts` when printing a constant string ending with a newline.

The program then performs the same arithmetic operations seen in the earlier exercise:

```bash
mov    DWORD PTR [rbp-0x4],0xc
mov    eax,DWORD PTR [rbp-0x4]
sub    eax,0x4
mov    DWORD PTR [rbp-0x8],eax
mov    eax,DWORD PTR [rbp-0x8]
add    eax,eax
add    eax,0x3
mov    DWORD PTR [rbp-0xc],eax
```

I therefore recognize the three local integer variables:

| Variable | Memory location | Value |
|---|---|---|
| `x` | `[rbp-0x4]` | 12 |
| `y` | `[rbp-0x8]` | 8 |
| `z` | `[rbp-0xc]` | 19 |

This is most likely equivalent to:

```c
int x = 12;
int y = x - 4;
int z = y * 2 + 3;
```

#### Block 2 — Conditional branch (`main+53` to `main+85`)

The following instructions introduce the new behaviour:

```bash
and    eax,0x1
test   eax,eax
jne    main+87
```

The value of `z` was previously loaded into `eax`.

As seen in the previous exercise, `and eax,0x1` isolates the least significant bit of the 32-bit integer:

- Even integer: result is 0.
- Odd integer: result is 1.

The `test eax,eax` instruction performs a bitwise AND without storing the result and updates FLAGS.

The conditional jump `jne` (also known as `jnz`) is taken when `ZF = 0`, meaning that the result of the preceding test was nonzero.

I therefore identify two execution paths:

- If `z` is even, `ZF = 1` and the jump is not taken.
- If `z` is odd, `ZF = 0` and the jump is taken.

If execution falls through, the program retrieves the original value of `z` from memory and loads the format string found using:

```bash
x/s 0x55555555601c
```

This displays **"Final value: %d\n"**.

The string's address is passed in `rdi`, while the integer value is passed in `esi` as the second argument to `printf`.

This branch is probably equivalent to:

```c
printf("Final value: %d\n", z);
```

After the `printf`, the unconditional `jmp main+112` skips the other branch and proceeds to the end of the function.

However, since `z = 19`, this branch will not execute in this particular program.

The calculation is:

```text
19       = 00010011 (binary)
19 & 1   = 1
ZF       = 0
jne      = jump taken
```

Execution therefore continues at `main+87`.

#### Block 3 — Alternative branch (`main+87` to `main+118`)

The other branch is:

```bash
mov    eax,DWORD PTR [rbp-0xc]
lea    rdx,[rip+0xe83]
mov    esi,eax
mov    rdi,rdx
mov    eax,0x0
call   printf@plt
```

There is not much new in this block other than the different format string.

Using:

```bash
x/s 0x55555555602d
```

displays **"%d is not even. Try again.\n"**.

The address of this string is passed in `rdi`, while the original value of `z` is passed in `esi`.

Since `z = 19`, I would therefore expect the program to output:

```text
Starting calculation...
19 is not even. Try again.
```

Both possible execution paths converge at `main+112`, after which `main` returns zero.

#### Actual C source code

I then inspected the original C source code and confirmed my reconstruction:

```c
#include <stdio.h>

int main() {
    printf("Starting calculation...\n");
    int x = 12;
    int y = x - 4;
    int z = y * 2 + 3;
    if (z % 2 == 0) {
        printf("Final value: %d\n", z);
    }
    else {
        printf("%d is not even. Try again.\n", z);
    }
    return 0;
}
```

#### New concepts reinforced

- Recognizing an `if/else` structure without a helper function.
- Using a bitwise AND instead of modulo to determine parity.
- Understanding the relationship between `test`, ZF and conditional jumps.
- Recognizing the fall-through branch and the jump destination.
- Recognizing an unconditional jump that skips the alternative branch.

--- 

### Conditional Branching and Bitwise Operations

| Instruction | Behaviour |
|---|---|
| `and dest,src` | Bitwise AND, storing the result in `dest`. |
| `or dest,src` | Bitwise OR, storing the result in `dest`. |
| `xor dest,src` | Bitwise XOR, storing the result in `dest`. |
| `test a,b` | Bitwise AND, updating FLAGS without storing the result. |
| `cmp a,b` | Computes `a-b`, updating FLAGS without storing the result. |
| `jmp` | Unconditional jump. |
| `je` / `jz` | Jump if equal / zero (`ZF = 1`). |
| `jne` / `jnz` | Jump if not equal / not zero (`ZF = 0`). |
| `jg` | Jump if signed greater than. |
| `jge` | Jump if signed greater than or equal to. |
| `jl` | Jump if signed less than. |
| `jle` | Jump if signed less than or equal to. |

**Note:** `test` and `cmp` update FLAGS. Conditional jumps then use these FLAGS to determine whether the jump should be taken.

**Note:** Conditional jumps do not necessarily correspond directly to the condition written in the C source code. The compiler may invert a condition to arrange the different execution paths.

The instructions following a conditional jump are known as the **fall-through path** when the jump is not taken.

#### Common patterns encountered

Checking whether a value is zero:

```bash
test eax,eax
je   label
```

Checking whether a signed integer is positive:

```bash
test eax,eax
jg   label
```

Checking parity:

```bash
and  eax,0x1
test eax,eax
```

The least significant bit of an even integer is 0, whereas that of an odd integer is 1.


### Program 5 — Iterative Power Calculation

I compiled `prog5` without inspecting the C source code and ran:

```bash
gdb -ex "set pagination off" prog5
```

I then examined the disassembly of `main` and its helper function, `powerIterative`.

**Relevant disassembly of `main`**

```asm
mov    DWORD PTR [rbp-0x4],0x5
mov    eax,DWORD PTR [rbp-0x4]
mov    edi,eax
call   powerIterative
mov    rdx,rax
mov    eax,DWORD PTR [rbp-0x4]
lea    rcx,[rip+0xe77]        # 0x555555556004
mov    esi,eax
mov    rdi,rcx
mov    eax,0x0
call   printf@plt
```

**Analysis of `main`**

1. The program reserves 16 bytes of stack space (`0x10`) and initializes a local 32-bit variable at `[rbp-0x4]` with the value 5.

2. The variable is loaded into `eax`, then copied into `edi` as the first argument to `powerIterative`. I confirmed the value using `x/d $rbp-0x4` and `print $eax` during execution.

3. After the function call, `p/d $rax` displayed `32`. Given the function name and argument, I suspected that it calculated `2^5`.

4. Examining `x/s 0x555555556004` displayed `"Iterative 2^%d = %llu\n"`.

   The arguments passed to `printf` are therefore:

   | Register | Argument |
   |---|---|
   | `rdi` | Address of the format string |
   | `esi` | Integer 5 (`%d`) |
   | `rdx` | Returned value 32 (`%llu`) |

   The `%llu` format specifier also suggested that the helper returned an `unsigned long long`.

**Disassembly of `powerIterative`**

```asm
0x555555555139 <+0>:     push   rbp
0x55555555513a <+1>:     mov    rbp,rsp
0x55555555513d <+4>:     mov    DWORD PTR [rbp-0x14],edi
0x5555555555140
```

The relevant instructions after the function prologue are:

```asm
mov    DWORD PTR [rbp-0x14],edi
mov    QWORD PTR [rbp-0x8],0x1
mov    DWORD PTR [rbp-0xc],0x0
jmp    powerIterative+32

shl    QWORD PTR [rbp-0x8],1
add    DWORD PTR [rbp-0xc],0x1

mov    eax,DWORD PTR [rbp-0xc]
cmp    eax,DWORD PTR [rbp-0x14]
jl     powerIterative+24

mov    rax,QWORD PTR [rbp-0x8]
pop    rbp
ret
```

**Analysis of the helper function**

I identified three variables:

| Memory location | Width | Inferred purpose | Initial value |
|---|---:|---|---:|
| `[rbp-0x14]` | 32 bits | Function argument / iteration limit | 5 |
| `[rbp-0xc]` | 32 bits | Loop counter | 0 |
| `[rbp-0x8]` | 64 bits | Running total | 1 |

The initial `jmp` goes directly to the comparison, ensuring that the loop condition is checked before the first iteration.

The loop body performs two operations:

- `shl QWORD PTR [rbp-0x8],1`: shifts the running total left by one bit, equivalent to multiplying it by two.
- `add DWORD PTR [rbp-0xc],0x1`: increments the loop counter.

The condition is then evaluated:

```asm
mov eax,DWORD PTR [rbp-0xc]
cmp eax,DWORD PTR [rbp-0x14]
jl  powerIterative+24
```

The comparison conceptually computes `counter - num`, and `jl` repeats the loop while the counter is smaller than the argument.

**Note:** `jl` tests `SF != OF`, not SF alone.

Once the counter reaches 5, the jump is not taken and the running total is loaded into `rax` as the return value.

| Completed iterations | Counter | Total |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 1 | 2 |
| 2 | 2 | 4 |
| 3 | 3 | 8 |
| 4 | 4 | 16 |
| 5 | 5 | 32 |

I therefore reconstructed the function as:

```c
unsigned long long powerIterative(int num) {
    unsigned long long total = 1;
    for (int counter = 0; counter < num; counter += 1) {
        total *= 2;
    }
    return total;
}
```

Running the program confirmed my prediction:

```text
Iterative 2^5 = 32
```

**Original C source (revealed after analysis)**

```c
#include <stdio.h>

unsigned long long powerIterative(int x) {
    unsigned long long result = 1;

    for (int i = 0; i < x; i++) {
        result *= 2;
    }

    return result;
}

int main() {
    int x = 5;
    printf("Iterative 2^%d = %llu\n", x, powerIterative(x));
    return 0;
}
```

My reconstructed logic matched the original program.

**New concepts encountered**

- Recognizing a precondition loop through an initial unconditional jump.
- Recognizing loop counters and signed comparisons.
- Multiplication by two using `shl`.
- Recognizing a 64-bit return value in `rax`.
- Using a format string to infer the likely data type.
- Passing three arguments to `printf`.
- The absence of `sub rsp` in the helper function is consistent with the System V red zone being used by a leaf function.

**GDB correction:** I originally used `x/u $rbp-0x8` to inspect the running total. The more explicit command is `x/1ug $rbp-0x8`, since the variable is 64-bit.

I also set a breakpoint at the `ret` instruction (`powerIterative+45`). At that point, `pop rbp` has already restored the caller's frame pointer, so examination of the helper's local variables using its `rbp` offsets should instead be performed earlier.

### Program 4 — Array Indexing and Iteration

I compiled the program without inspecting the C source code and examined the disassembly of `main` and its helper function, `printArray`.

**Relevant disassembly of `main`**

```asm
sub    rsp,0x20
mov    DWORD PTR [rbp-0x20],0x1
mov    DWORD PTR [rbp-0x1c],0x2
mov    DWORD PTR [rbp-0x18],0x3
mov    DWORD PTR [rbp-0x14],0x4
mov    DWORD PTR [rbp-0x10],0x5
mov    DWORD PTR [rbp-0x4],0x5

lea    rax,[rip+0xe29]        # 0x555555556008
mov    rdi,rax
mov    eax,0x0
call   printf@plt

mov    edx,DWORD PTR [rbp-0x4]
lea    rax,[rbp-0x20]
mov    esi,edx
mov    rdi,rax
call   printArray
```

**Analysis of `main`**

The program reserves `0x20` (32 bytes) of stack space and stores five consecutive 32-bit values: `1, 2, 3, 4, 5`.

Examining `x/s 0x555555556008` displayed `"Array values: "`, which, combined with the name `printArray`, suggested that these values formed an array.

| Memory location | Inferred variable |
|---|---|
| `[rbp-0x20]` | `arr[0] = 1` |
| `[rbp-0x1c]` | `arr[1] = 2` |
| `[rbp-0x18]` | `arr[2] = 3` |
| `[rbp-0x14]` | `arr[3] = 4` |
| `[rbp-0x10]` | `arr[4] = 5` |
| `[rbp-0x4]` | `size = 5` |

I initially wondered why the value 5 was stored twice, but realized that the second occurrence was probably a separate local variable representing the array's size.

Although the stack grows downwards, the array elements are stored consecutively at increasing memory addresses.

Before calling `printArray`, the program passes:

| Register | Contents |
|---|---|
| `rdi` | Address of the first array element (`rbp-0x20` in `main`) |
| `esi` | Integer array size, 5 |

This is equivalent to:

```c
printArray(arr, size);
```

**Disassembly of `printArray` — relevant instructions**

```asm
push   rbp
mov    rbp,rsp
sub    rsp,0x20

mov    QWORD PTR [rbp-0x18],rdi
mov    DWORD PTR [rbp-0x1c],esi
mov    DWORD PTR [rbp-0x4],0x0
jmp    printArray+72

mov    eax,DWORD PTR [rbp-0x4]
cdqe
lea    rdx,[rax*4+0x0]
mov    rax,QWORD PTR [rbp-0x18]
add    rax,rdx
mov    eax,DWORD PTR [rax]

lea    rdx,[rip+0xe86]        # 0x555555556004
mov    esi,eax
mov    rdi,rdx
mov    eax,0x0
call   printf@plt

add    DWORD PTR [rbp-0x4],0x1
mov    eax,DWORD PTR [rbp-0x4]
cmp    eax,DWORD PTR [rbp-0x1c]
jl     printArray+24

mov    edi,0xa
call   putchar@plt
nop
leave
ret
```

**Analysis of the helper function**

The helper stores its two arguments and initializes a loop counter:

| Memory location (inside `printArray`) | Width | Inferred variable |
|---|---:|---|
| `[rbp-0x18]` | 64 bits | Pointer to the array |
| `[rbp-0x1c]` | 32 bits | Array size |
| `[rbp-0x4]` | 32 bits | Loop counter `i`, initially 0 |

As in Program 5, the initial unconditional jump goes directly to the loop condition.

#### Accessing an array element

The most difficult part for me was understanding the following sequence:

```asm
mov    eax,DWORD PTR [rbp-0x4]
cdqe
lea    rdx,[rax*4+0x0]
mov    rax,QWORD PTR [rbp-0x18]
add    rax,rdx
mov    eax,DWORD PTR [rax]
```

This sequence performs what is simply `arr[i]` in C.

| Instruction | Meaning |
|---|---|
| `mov eax,DWORD PTR [rbp-0x4]` | Load the loop index `i`. |
| `cdqe` | Sign-extend the 32-bit index into 64-bit `rax`. |
| `lea rdx,[rax*4+0x0]` | Compute the byte offset `i * 4`. |
| `mov rax,QWORD PTR [rbp-0x18]` | Load the base address of the array. |
| `add rax,rdx` | Compute the address of the element `arr[i]`. |
| `mov eax,DWORD PTR [rax]` | Dereference the address and read the integer. |

The underlying calculation is:

```text
address of arr[i] = base address + i * sizeof(int)
```

In this program:

```text
address of arr[i] = base address + i * 4
```

For example, inside `main`:

| Index | Byte offset from array base | Value |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 4 | 2 |
| 2 | 8 | 3 |
| 3 | 12 | 4 |
| 4 | 16 | 5 |

This is equivalent to the C pointer expression:

```c
*(arr + i)
```

The multiplication by the element size is implicit in C pointer arithmetic.

#### Printing and repeating the loop

Examining `x/s 0x555555556004` displayed `"%d "`.

The array element is passed in `esi`, while the format string's address is passed in `rdi`.

This corresponds to:

```c
printf("%d ", arr[i]);
```

The counter is then incremented by one and compared with the array's size. The `jl` instruction repeats the loop while `i < size`.

Once the loop finishes, the program executes:

```asm
mov  edi,0xa
call putchar@plt
```

The value `0xa` corresponds to decimal 10, which is the ASCII newline character.

This is equivalent to:

```c
putchar('\n');
```

I reconstructed the helper function as:

```c
void printArray(int arr[], int n) {
    for (int i = 0; i < n; i += 1) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}
```

Running the program confirmed my predicted output:

```text
Array values: 1 2 3 4 5
```

**Original C source (revealed after analysis)**

```c
#include <stdio.h>

void printArray(int arr[], int size) {
    for (int i = 0; i < size; i++) {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

int main() {
    int arr[] = {1, 2, 3, 4, 5};
    int size = sizeof(arr) / sizeof(arr[0]);

    printf("Array values: ");
    printArray(arr, size);

    return 0;
}
```

My reconstructed logic matched the original source. However, I had initially reconstructed the size variable as:

```c
int size = 5;
```

The original instead used `sizeof(arr) / sizeof(arr[0])`.

Since this fixed-size array occupies 20 bytes and each integer occupies 4 bytes, the compiler evaluates the expression to 5 during compilation. Both expressions can therefore produce the same assembly instruction.

**New concepts encountered**

- Recognizing arrays through consecutive memory locations.
- Passing an array's base address to a function.
- Distinguishing a 64-bit pointer from a 32-bit integer.
- Sign extension using `cdqe`.
- Recognizing indexed memory access and pointer arithmetic.
- Using `lea` for arithmetic without dereferencing memory.
- Recognizing `arr[i]` as an address calculation followed by a memory read.
- Recognizing ASCII newline (`0xa`) and compiler substitution of `printf` with `putchar`.
- Understanding that different source expressions can produce identical compiled instructions.


---

### Loops, Shifts and Array Indexing

| Instruction | Behaviour |
|---|---|
| `cmp a,b` | Computes `a-b` and updates FLAGS without storing the result. |
| `jl` | Jump if signed less than (`SF != OF`). |
| `jge` | Jump if signed greater than or equal (`SF == OF`). |
| `jg` | Jump if signed greater than (`ZF = 0` and `SF == OF`). |
| `jle` | Jump if signed less than or equal (`ZF = 1` or `SF != OF`). |
| `shl dest,n` | Shift bits left by `n` positions, equivalent to multiplication by 2^n within the operand's width. |
| `cdqe` | Sign-extend the 32-bit value in `eax` into 64-bit `rax`. |

#### Recognizing loops

A loop may begin with an unconditional jump to its condition.

This ensures that the condition is evaluated before the first iteration,
as required by a `for` or `while` loop.

A conditional backward jump often indicates repetition.

#### Recognizing array indexing

Array elements occupy consecutive memory locations.

The address of an element is computed as:

    element_address = base_address + index * element_size

For an array of 32-bit integers:

    element_address = base_address + index * 4

A possible assembly pattern is:

```asm
mov eax, [counter]
cdqe
lea rdx, [rax*4]
mov rax, [array_pointer]
add rax, rdx
mov eax, DWORD PTR [rax]
```

This corresponds to reading `arr[i]`.

Remember:
- `lea` computes an address or arithmetic expression.
- `mov` with a memory source dereferences the address.
- An array's elements are not reversed simply because the stack grows downwards.

#### Reverse engineering limitations

Different C expressions may compile into identical assembly.

For example, for a fixed-size array containing five integers:

```c
int size = 5;
int size = sizeof(arr) / sizeof(arr[0]);
```

These can produce the same machine instructions.

The objective is to reconstruct the program's behaviour, not necessarily
recover the exact original source code.
