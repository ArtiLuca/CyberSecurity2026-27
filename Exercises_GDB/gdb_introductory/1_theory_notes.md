Following the *preliminaries* I ran `uname -m` which shows `X86_64` so I'm all set.  
Also, to avoid always having to put `-M intel` for Intel syntax (recommended by course notes) I ran `echo "set disassembly-flavor intel" >> ~/.gdbinit` during setup.

## Some notes first...

Today, general-purpose registers in x86-64 are **64 bits (8 bytes)**, but historically: 

 - started with 16 bits `ax` with ability to address upper and lower byte using `ah` and `al`
 - moved to 32 bits `eax`, where `ax`, `ah`, `al` still work for backwards compatability
 - upgraded to 64 bits `rax` but here we prefix with *R*
 - `rax` contains `eax` contains `ax` which consists of two halves, only `rax`, `rbx`, `rcx` and `rdx` have the corresponding traditional high-byte registers (`ah, bh, ch, dh`).


Visual Representation:

```text
bit: 63                                32 31             16 15     8 7       0 
     +-----------------------------------+-----------------+--------+--------+ 
rax  |                            64 bits (8 bytes)                          | 
     +-----------------------------------+-----------------+--------+--------+ 
eax                                      |             32 bits (4 bytes)     | 
                                         +-----------------+--------+--------+ 
ax                                                         |      16 bits    | 
                                                           +--------+--------+ 
ah / al                                                    |   ah   |   al   | 
                                                           +--------+--------+  
```

**Note:** *Writing* to `eax` automatically clears the upper 32 bits of `rax` and *writing to* `ax`, `ah`, or `al` leaves the other bits unchanged.                                                           

The **general purpose registers** started with 8 (`rax`, `rbx`, `rcx`, `rdx`) and then: 

 - `rsi` stands for **source index**, it typically holds a memory address where to read from (the `rcx` holds the number of bytes or repetition count in certain repeated string operations); or holds function arguments
 - `rdi` stands for **destination index**, it typically holds a memory address where to write to; or holds function arguments
 - `rbp` stands for **base pointer**. Sometimes this is called the **frame pointer** (*BP* or *FP*)
 - `rsp` stands for **stack pointer**. It points to the top of the stack (i.e., newest item)

Now, there are **are 16 general purpose registers**, since they added the 8 additional registers `R8` -- `R15`.

There are also special registers: 

 - `rip` is the instruction pointer. Sometimes called program counter (IC, IP, or PC). It points to the next upcoming instruction in memory. It advances to the next every time an instruction is executed. It can jump e.g., when we call functions or check conditionals if/else.

 - `FLAGS` Besides the normal registers, the CPU has special flags (bits) that are set or unset based on computations. We can access/read these flags, some instructions operate on these flags. Flags include:
    - `ZF` (zero flag). Set when the result of an applicable operation is zero
    - `OF` (overflow flag). Indicates that a signed arithmetic result cannot be represented within the operand's width.
    - `CF` (carry flag). Indicates an unsigned carry or borrow in arithmetic operations.
 
 - many other registers; we do not care about most of them...

---

Calling Conventions 

We saw some conventions, assuming System V:

 - When calling a function, pass arguments in this order `rdi, rsi, rdx, rcx`, and then `r8, r9`
 - When calling a syscall, pass arguments in this order `rdi, rsi, rdx, r10`, and then `r8, r9` (assume x86_64)
 - When returning from a function/syscall, put the result in `rax`. There are ways to return multiple values or floating point values (e.g., using `XMM0`)

**Note:** In *caller-saved* registers (general-purpose reg. `rax, rcx, rdx, rsi, rdi, r8–r11`) the caller preserves any values it still needs. In *callee-saved* registers (general-purpose reg. `rbx, rbp, r12–r15`) the called function must preserve their original values if it modifies them. The **stack pointer** must also be restored.

---

Operands

Following Intel syntax, we saw how there is usually first the *opcode*, then the *destination* (register or memory address), and then a list of other *operands* (typically registers or values). 

Operands can be:

 - a **register** (ex. `rax`)
 - an **immediate value** (ex. `0x123`)

 - a **memory address**, usually shown with square brackets (ex. `[rbx]` or `[rbx + 8]`); the CPU reads what is stored in memory at the provided address and uses that value as operand. For example:
    - `mov eax, [rbx]` **reads from** memory 
    - `mov [rbx], eax` **writes to** memory 

 - **labels** sometimes we can set labels and pass labels as operands. Labels are typically short, human-readable strings
 - **implicit operands**. Sometimes opcodes use redefined hard-coded registers or flags.

---

Opcodes

There are many more, but a brief summary of three useful ones:

 1. `lea`: `0x8d` as byte(s).  
 Load effective address. Takes two operands, a destination register, and an address. Example: `lea rax, [rbx + 8]` computes the address (treating whatever is in `rbx` as address and adding 8 to it) and then stores it (i.e., the address) in `rax`. The address is never dereferenced, i.e., `lea` does not access what is stored at the computed address.

 2. `mov`: uses multiple forms as byte(s).  
 This is a whole family; `mov rax` has a different machine-code encoding to `mov rbx`. Typically takes two arguments, first one is a destination register (or destination address), the second value is a register, immediate value, or address. `mov` copies or writes whatever is the 2nd operand into the first. If the second parameter is an address, `mov` will compute the address (like `lea`) and then (unlike `lea`) resolve the address and use whatever the address is pointing to as value. 

 3. `nop`: `0x90` as byte(s).  
 Performs no architectural operation, apart from advancing instruction execution. Inserted for padding e.g., temporal padding or padding in memory/program layout. Can be useful in attacks (e.g., `nop sled`)


**Note from prof:** consider adding opcodes, whenever we discussed or encountered them in class. 
 - basic arithmetic: increment, decrement, add, subtract, multiply
 - binary operations such as and, or, xor, not, bit-rotation/masking
 - stack orations: push, pop, stack frame: enter/leave
 - branching, loops, testing/comparing, jumping
 - program flow operations: call, ret, syscall
 
There is no need to write down every opcode and every single weird case. This is not supposed to be a programmers' reference but should help you reverse engineering. When adding opcodes try and think about what would help you understand what the program is doing, when you see the opcode.

---

Using GDB

Program Execution and Breakpoints Execution

 - `start` will place a *temporary* breakpoint on main and will start execution (until the breakpoint is reached)
 - `run` will execute the program from the beginning (regardless of where you currently are). Consider setting breakpoints ahead of time.
 - `continue` will continue program execution from your current position up to the next breakpoint, or another stopping condition, including program termination.
 - `nexti` will execute the next instruction / if this is a function call step over (i.e., pause after the function has returned)
 - `stepi` will execute the next instruction / if this is a function call, it will step into the function
 
 - other:
    - `next` will execute the next line (e.g., in a C program) / if this is a function call step over (i.e., pause after the function has returned)
    - `step` will execute the next line (e.g., in a C program) / if this is a function call, it will step into the function

---

Breakpoints

 - `info breakpoints` to list all breakpoints
 - set breakpoints with `break <reference>`. `reference` can be the name of a function e.g., `main` or a memory address (using star) e.g., `*0x123456`. If you have the C source code, you can also break at a specific line number of a specific file e.g., `filename:42` will break program execution when line 42 of file with `filename` is reached
 - you can delete, enable, and disable breakpoints
 - breakpoints can have conditions. you can write break `my_function if x == 1`

---

Inspection

 - `disassemble` will show you assembly for wherever your program is currently paused at (cf. program counter/instruction counter). Pass the name of a function (e.g., `main`) to obtain disassembly for that respective function. If source code is available, the option `/m` mixes disassembly and source code (e.g., `disassemble /m main`, although `/s` is now preferred for mixed source and assembly output)

 - `examine` allows to inspect memory, whereas `print` can evaluate expressions, including register contents. For example: 
    - `print $rax` displays the value stored in `rax` 
    - `x $rax` examines the memory at the address stored in `rax`
    - `x/s $rax` intrepretes the memory at that address as a string
    - `info registers` displays register contents. 
    
 - The command `examine` can be further configured with three parameters `examine/<num><format><size>`
    - `<num>` An integer defining the number of (consecutive) items to examine.
    - `<format>` with `x` for hex, `d` for decimal, `i` as instruction, `c` as single (ASCII) character, `s` as string (assumes strings are 0 null terminated i.e., end with byte `0x00`), `u` for unsigned decimal
    - `size` with `b` for a single byte, `h` for half-word, i.e., 2bytes, `w` for a 32bit word i.e., 4bytes, and `g` for a giant 64bit word i.e., 8bytes
    - example: `x/15sb 0x12314567812345678` requests the print of 15 consecutive strings starting from address `0x1234567812345678` (not necessarily the next 15 bytes)
    - example: `x/11i $rip` will print the next 11 instructions from wherever the program counter (instruction pointer) points to

 - `print <expression>` were `expression` is a valid C expression. Prints the output of the expression. Example `print my_array[index+1]`.  Assumes that you have C source code.  
 *Note:* Actually, source code is not required for evaluating numerical expressions or inspecting registers. Debugging symbols help with named variables.

 #### Addendum - 27/12/2026

 ---

## Personal Review — Introductory Reverse Engineering

Based on my independent analysis of Programs 1–5, including Program 2B and the two ALT versions.

My main difficulties were not in reconstructing the algorithms themselves, but rather in understanding some underlying CPU operations, memory addressing, operand sizes and the precise interpretation of FLAGS.

### 1. Register contents vs. memory addresses

**Priority: High**

A register contains bits. Whether those bits represent an integer, an address or another type of value depends on how the program uses them.

| Instruction | Meaning |
|---|---|
| `mov eax,5` | Store the number 5 in `eax`. |
| `mov eax,ebx` | Copy the contents of `ebx` into `eax`. |
| `mov eax,[rbx]` | Read 4 bytes from memory at the address contained in `rbx`. |
| `mov [rbx],eax` | Write 4 bytes to memory at the address contained in `rbx`. |
| `lea rax,[rbx+8]` | Calculate `rbx + 8` without accessing memory. |

For example, suppose `rbx` contains the address `0x1000`, and the 32-bit integer stored at that memory address is `42`.

```text
Register rbx           Memory
+----------+           +--------------+
|  0x1000  | --------> | 0x1000: 42   |
+----------+           +--------------+
```

Considering each instruction independently:

| Instruction | Result |
|---|---|
| `mov rax,rbx` | `rax = 0x1000` |
| `mov eax,[rbx]` | `eax = 42` |
| `lea rax,[rbx+8]` | `rax = 0x1008` |

The equivalent mental model in C/C++ is:

```c
int x = 42;
int* ptr = &x;
int value = *ptr;
```

**Remember:**

- A register containing an address does not contain the data stored at that address.
- A register containing an integer does not necessarily contain an address.
- When a register points to a string, it contains the string's address rather than the entire string itself.
- `lea` calculates an effective address without dereferencing it.
- A memory operand in `mov` accesses the memory at the computed address.

### 2. Operand sizes and register subdivisions

**Priority: High**

The numerical value of an immediate operand does not determine the width of the operation.

For example:

```asm
and eax,0x1
```

Although the immediate value is only 1, the operation on `eax` is 32-bit.

| Designation | Bits | Bytes |
|---|---:|---:|
| `BYTE PTR` | 8 | 1 |
| `WORD PTR` | 16 | 2 |
| `DWORD PTR` | 32 | 4 |
| `QWORD PTR` | 64 | 8 |

#### Register subdivisions

| Register | Portion of `rax` | Size |
|---|---|---:|
| `rax` | Bits 63–0 | 64 bits |
| `eax` | Bits 31–0 | 32 bits |
| `ax` | Bits 15–0 | 16 bits |
| `ah` | Bits 15–8 | 8 bits |
| `al` | Bits 7–0 | 8 bits |

These names refer to overlapping portions of the same architectural register.

Important rules:

- Writing to `eax` automatically clears the upper 32 bits of `rax`.
- Writing to `ax`, `ah` or `al` leaves the remaining bits unchanged.
- `cdqe` sign-extends the signed 32-bit value in `eax` into 64-bit `rax`.

A `DWORD PTR` operation does not necessarily indicate an `int` declaration. It merely specifies that the memory operand occupies four bytes. The original C data type must be inferred from context.

### 3. Stack direction vs. array direction

**Priority: High**

The stack grows towards lower memory addresses on x86-64.

However:

- Array elements are stored consecutively in increasing memory-address order.
- Function arguments are not reversed simply because the stack grows downwards.
- Instructions follow program control flow, rather than executing backwards.

For example:

```c
int arr[] = {1, 2, 3};
```

could have the following memory layout:

| Memory location | Contents |
|---|---|
| `[rbp-0x20]` | `arr[0] = 1` |
| `[rbp-0x1c]` | `arr[1] = 2` |
| `[rbp-0x18]` | `arr[2] = 3` |

The offsets become less negative because the actual memory addresses are increasing.

The address of an array element can be calculated as:

```text
element_address = base_address + index * element_size
```

For the 32-bit integer array in Program 4:

```text
element_address = base_address + index * 4
```

The following instruction:

```asm
sub rsp,0x10
```

reserves 16 bytes of stack space. It does not necessarily mean that the program declares exactly 16 bytes of local variables, since some space may be used for alignment or padding.

### 4. FLAGS and conditional jumps

**Priority: High**

I correctly recognized the overall structure of conditions and loops, but sometimes reversed the conditions under which the conditional jumps were taken.

The important distinction is between calculating a condition and using that condition to determine program flow.

| Instruction | Behaviour |
|---|---|
| `cmp a,b` | Computes `a-b`, updates FLAGS and discards the result. |
| `test a,b` | Computes `a & b`, updates FLAGS and discards the result. |
| Conditional jump | Examines FLAGS to determine whether to jump. |

Important FLAGS:

| Flag | Meaning |
|---|---|
| `ZF` | Zero Flag — the result was zero. |
| `SF` | Sign Flag — the most significant bit of the result is set. |
| `OF` | Overflow Flag — signed arithmetic overflow occurred. |
| `CF` | Carry Flag — unsigned carry or borrow occurred. |

#### Example: signed integer comparison

Suppose `eax = 3`:

```asm
cmp eax,5
```

Conceptually:

```text
3 - 5 = -2

ZF = 0
SF = 1
OF = 0
```

The following table shows which jumps would be taken after this comparison:

| Instruction | Meaning | Required condition | Taken? |
|---|---|---|---|
| `je` / `jz` | Equal / zero | `ZF = 1` | No |
| `jne` / `jnz` | Not equal / nonzero | `ZF = 0` | Yes |
| `jl` | Signed less than | `SF != OF` | Yes |
| `jge` | Signed greater or equal | `SF == OF` | No |
| `jg` | Signed greater than | `ZF = 0` and `SF == OF` | No |
| `jle` | Signed less or equal | `ZF = 1` or `SF != OF` | Yes |

For signed comparisons, the Sign Flag alone is insufficient in the general case because signed overflow may occur.

#### Common patterns

Testing whether an integer is zero:

```asm
test eax,eax
je   label
```

Testing whether a signed integer is positive:

```asm
test eax,eax
jg   label
```

Checking whether an integer is even:

```asm
and  eax,0x1
test eax,eax
je   label
```

The bitwise AND isolates the least significant bit. The result is zero for an even integer and one for an odd integer.

**Important:** Conditional jumps do not necessarily represent the same condition written in the original C source code. The compiler may invert a condition or rearrange the branches.

Instead of assuming that a jump represents an `if` or an `else`, examine:

1. What happens when the jump is taken.
2. What happens when it is not taken (the fall-through path).
3. Where the execution paths converge.

### 5. Calling conventions

**Priority: Consolidation**

Under the System V AMD64 calling convention, the first six integer or pointer arguments are generally passed using the following registers:

| Argument | 64-bit register | 32-bit portion |
|---|---|---|
| 1st | `rdi` | `edi` |
| 2nd | `rsi` | `esi` |
| 3rd | `rdx` | `edx` |
| 4th | `rcx` | `ecx` |
| 5th | `r8` | `r8d` |
| 6th | `r9` | `r9d` |

The order in which the instructions initialize these registers does not change their argument positions.

An important distinction is whether an argument is passed as a value or as an address:

```c
printf("%d", x); // Integer value
scanf("%d", &x); // Address of integer
```

For an array passed to a function:

```c
printArray(arr, size);
```

the first argument is a pointer to the first element, while the second argument is the integer array size.

#### Function return

- `rax` (or its appropriate lower portion) normally contains the integer or pointer return value.
- `pop rbp` restores the previous frame pointer when it was saved in the prologue.
- `ret` transfers control back to the caller.
- `leave` restores the stack frame in the usual frame-pointer-based function layout.

The return value is not passed through `pop rbp`.

### 6. GDB inspection and execution state

**Priority: Consolidation**

| GDB command | Behaviour |
|---|---|
| `p/d $eax` | Print register contents in decimal. |
| `p/x $rax` | Print register contents in hexadecimal. |
| `x/1dw $rbp-4` | Examine one 32-bit signed decimal value in memory. |
| `x/1ug $rbp-8` | Examine one 64-bit unsigned decimal value in memory. |
| `x/s $rax` | Interpret memory at the address in `rax` as a null-terminated string. |
| `x/5dw $rax` | Examine five consecutive 32-bit decimal values in memory. |
| `x/i $rip` | Examine the instruction at the current instruction pointer. |

Important distinctions:

- `print $rax` examines the contents of the register.
- `x $rax` examines memory at the address contained in the register.
- The instruction marked with `=>` is the instruction about to execute.
- Inspect local variables while the corresponding function's stack frame is still active.
- Explicitly specify the memory unit size when examining values, since GDB may otherwise reuse previous settings.

For RIP-relative addressing:

```asm
lea rax,[rip+offset]
```

the effective address is calculated relative to the address of the following instruction, not the beginning of the current instruction.

GDB often displays the calculated address in a comment beside the instruction, so it is usually unnecessary to calculate it manually.

### 7. Recognizing patterns rather than reconstructing exact source code

The compiler may produce machine instructions that differ substantially from the original C expressions.

| Original C | Possible compiled implementation |
|---|---|
| `x * 2` | `add eax,eax` |
| `x * 2` | `shl eax,1` |
| `x % 2 == 0` | Bitwise AND and boolean inversion |
| `printf("\n")` | `putchar('\n')` |
| Printing a constant string ending with a newline | `puts` |
| `sizeof(arr) / sizeof(arr[0])` | Constant calculated during compilation for a fixed-size array |
| `arr[i]` | Address calculation followed by memory dereferencing |

The `sizeof` example from Program 4 illustrates that different source expressions can produce identical machine instructions.

The programs I examined were compiled without explicitly requesting optimization. With compiler optimization enabled, equivalent operations may produce shorter or substantially different assembly.

The objective of reverse engineering is to understand and reconstruct the program's behaviour, not necessarily recover the exact original source code.

---

### Overall assessment

Based on my introductory exercises (not a formal test):

| Competency | Current understanding |
|---|---|
| Reconstructing arithmetic operations | 🟢 Strong |
| Recognizing function calls | 🟢 Strong |
| Understanding function arguments and return values | 🟢 Good |
| Recognizing `if/else` structures | 🟢 Good |
| Recognizing loops | 🟢 Good |
| Reconstructing program behaviour | 🟢 Strong |
| Using GDB interactively | 🟢 Good |
| Distinguishing values from addresses | 🟡 Needs consolidation |
| Operand sizes | 🟡 Needs consolidation |
| Stack and array memory layout | 🟡 Needs consolidation |
| Precise interpretation of FLAGS | 🟡 Needs consolidation |

#### Before moving on

Spend approximately 20–30 minutes revisiting:

- [ ] Values, addresses and dereferencing.
- [ ] Operand sizes and register subdivisions.
- [ ] Stack layout versus array layout.
- [ ] FLAGS and conditions for jumps.

No additional introductory programs are necessary.

Next: familiarize myself with GEF and continue with the official course material and Chapter 14 introductory exercises.

The next skill to develop is identifying which parts of an unfamiliar program are relevant, rather than necessarily understanding every individual instruction.

---

## Addendum — Pwn.college Assembly Exercises (29–30/12/2026)

Additional concepts encountered while completing the Registers, Arithmetic
and Endianness challenges.

### 1. GCC compilation flags

The introductory reverse engineering exercises recommend compiling C programs using:

```bash
gcc -O0 -fno-stack-protector -no-pie -fno-pie -o toy toy.c
```

| Flag | Meaning |
|---|---|
| `-O0` | Disables most compiler optimizations, generally making assembly easier to relate to the source code. |
| `-g` | Includes debugging information, useful when analysing a program with GDB. |
| `-fno-stack-protector` | Disables compiler-generated stack protector checks. |
| `-fno-pie` | Disables position-independent executable code generation. |
| `-no-pie` | Instructs the linker not to produce a position-independent executable. |
| `-o toy` | Specifies the output filename. |

**PIE (Position-Independent Executable):** allows the executable to be loaded at different base addresses at runtime.

Disabling PIE generally means that addresses within the main executable remain consistent between `objdump` and GDB.

This does not mean that all memory addresses, such as those belonging to the stack, heap or shared libraries, remain constant.

These compilation options are useful for educational exercises because they simplify analysis. They are not recommended security settings for production software.

### 2. Static vs. dynamic analysis

Two complementary approaches to reverse engineering:

| Approach | Description | Example tool |
|---|---|---|
| Static analysis | Examine the compiled program without executing it. | `objdump` |
| Dynamic analysis | Observe program behaviour, registers and memory during execution. | `gdb` |

Static analysis may be sufficient for understanding arithmetic, control flow and constants embedded in a binary.

Dynamic analysis is particularly useful for confirming hypotheses about program behaviour.

#### objdump

General syntax:

```bash
objdump [options] executable
```

Disassemble the executable using Intel syntax:

```bash
objdump -d -M intel ./program
```

Disassemble only the `main` function:

```bash
objdump -d -M intel --disassemble=main ./program
```

Display the section headers:

```bash
objdump -h ./program
```

Dump the contents of the read-only data section:

```bash
objdump -s -j .rodata ./program
```

| Option | Meaning |
|---|---|
| `-d` | Disassemble machine instructions. |
| `-M intel` | Use Intel assembly syntax. |
| `--disassemble=main` | Disassemble the specified function. |
| `-h` | Display section headers. |
| `-s` | Display raw section contents. |
| `-j SECTION` | Restrict inspection to a specified section. |

In disassembly output, we can generally distinguish:

```text
Address    Machine code   Assembly instruction

40132a:    48 8d 45 f8     lea rax,[rbp-0x8]
```

Unlike GDB, these commands do not execute the program.

### 3. Additional arithmetic and bitwise instructions

Following Intel syntax, the destination operand generally comes first.

| Instruction | Example | Equivalent operation |
|---|---|---|
| `add` | `add eax,5` | `eax += 5` |
| `sub` | `sub eax,5` | `eax -= 5` |
| `imul` | `imul eax,edx` | `eax *= edx` |
| `shl` | `shl eax,4` | `eax <<= 4` |
| `shr` | `shr eax,4` | Logical right shift by 4 bits |
| `xor` | `xor eax,0xff` | `eax ^= 0xff` |
| `and` | `and eax,0xff` | `eax &= 0xff` |
| `or` | `or eax,0xff` | `eax \|= 0xff` |

For fixed-width unsigned arithmetic, a left shift by `n` bits is equivalent to multiplication by `2^n`, discarding bits that exceed the operand width.

For example, assuming no overflow:

```asm
shl eax,4
```

is equivalent to multiplying the value by 16.

**Note:** Although `imul` is a signed multiplication instruction, its two-operand form produces the same lower-width result as unsigned multiplication. This is relevant when only the lower 32 bits are retained.

### 4. Fixed-width arithmetic and integer wraparound

A 32-bit unsigned integer can represent values from:

```text
0 to 2^32 - 1
```

Or equivalently:

```text
0x00000000 to 0xffffffff
```

When unsigned arithmetic exceeds this range, the result wraps around modulo `2^32`.

For example:

```text
0xffffffff + 1 = 0x00000000
```

Python integers have arbitrary precision, so this wraparound does not occur automatically.

To simulate a 32-bit unsigned value in Python:

```python
MASK32 = 0xffffffff

value = (value + 1) & MASK32
```

The mask preserves only the lower 32 bits.

General masks:

| Integer width | Mask |
|---|---|
| 8 bits | `0xff` |
| 16 bits | `0xffff` |
| 32 bits | `0xffffffff` |
| 64 bits | `0xffffffffffffffff` |

This technique is useful when reconstructing arithmetic operations performed on fixed-width registers or memory operands.

### 5. Reversing arithmetic operations

Certain operations can be reversed if the applied operands are known.

| Original operation | Inverse operation |
|---|---|
| `x + k` | Subtract `k` |
| `x - k` | Add `k` |
| `x ^ k` | XOR with `k` again |

XOR is its own inverse:

```text
(x ^ k) ^ k = x
```

When reversing a sequence of operations, apply the inverses in reverse order.

Example:

```python
MASK32 = 0xffffffff

# Forward computation
result = ((x ^ key) - constant) & MASK32

# Reverse computation
x = ((result + constant) ^ key) & MASK32
```

Not every operation is necessarily reversible.

For example, bit shifts can discard information, and multiplication may not have a unique inverse under fixed-width modular arithmetic.

### 6. Recognizing scanf in assembly

Consider:

```c
scanf("%d %d %d", &a, &b, &c);
```

Under the System V AMD64 calling convention:

| Register | Contents |
|---|---|
| `rdi` | Address of the format string |
| `rsi` | Address of `a` |
| `rdx` | Address of `b` |
| `rcx` | Address of `c` |

The compiler may initialize these registers in any order. Their argument positions remain determined by the calling convention.

The `lea` instructions before the call are particularly useful for identifying where input variables are stored in the stack frame.

For example:

```asm
lea rcx,[rbp-0x10]
lea rdx,[rbp-0xc]
lea rsi,[rbp-0x8]
```

Therefore:

```text
a -> [rbp-0x8]
b -> [rbp-0xc]
c -> [rbp-0x10]
```

After `scanf` returns, `eax` contains its return value: the number of input items successfully assigned, or EOF if an input failure occurs before the first assignment.

A common pattern is:

```asm
call scanf
cmp  eax,3
je   valid_input
```

This checks whether three input values were successfully read and assigned.

The return value in `eax` is not itself one of the user-supplied values.

**Additional observation:** Before variadic functions such as `printf` and `scanf`, the compiler often clears `eax`. Under the System V AMD64 calling convention, `al` communicates an upper bound on the number of vector registers used for passing arguments.

### 7. Endianness (byte order)

Endianness describes the order in which the bytes of a multi-byte value are stored in memory.

- **Big-endian:** most significant byte at the lowest memory address.
- **Little-endian:** least significant byte at the lowest memory address.

x86-64 uses little-endian byte order.

For example, the 64-bit integer:

```text
0x1122334455667788
```

has the following little-endian memory representation:

```text
Address:   A   A+1 A+2 A+3 A+4 A+5 A+6 A+7
Bytes:     88  77  66  55  44  33  22  11
```

The bytes are stored in the opposite order from the usual written hexadecimal representation.

**Important:** Reverse whole bytes (pairs of hexadecimal digits), not individual hexadecimal digits.

Endianness does not change the numerical value itself. It changes how its bytes are represented in memory.

#### Python conversion

Convert a sequence of hexadecimal bytes into an integer by interpreting the bytes in little-endian order:

```python
raw = bytes.fromhex("88 77 66 55 44 33 22 11")

value = int.from_bytes(raw, byteorder="little")

print(hex(value))
# 0x1122334455667788
```

The opposite conversion:

```python
value = 0x1122334455667788

raw = value.to_bytes(8, byteorder="little")

print(raw.hex(" "))
# 88 77 66 55 44 33 22 11
```

### 8. Inspecting read-only data (.rodata)

An ELF executable generally contains several sections.

Common examples:

| Section | Typical contents |
|---|---|
| `.text` | Executable machine instructions |
| `.rodata` | Read-only constants and string literals |
| `.data` | Initialized writable data |
| `.bss` | Zero-initialized writable data |

To inspect constants stored in `.rodata`:

```bash
objdump -s -j .rodata ./program
```

Example output:

```text
402020 88776655 44332211 48656c6c 6f000000
```

The first column is the address of the first displayed byte.

The following columns contain raw bytes in increasing address order.

Each group of eight hexadecimal digits represents four bytes, not necessarily a single 32-bit integer.

In this example, the first eight bytes at address `0x402020` represent the little-endian 64-bit integer `0x1122334455667788`.

### 9. GDB — Additional inspection commands

#### Automatic display

Instead of manually examining a register or memory address after every instruction, GDB can automatically display its contents whenever execution stops.

```gdb
display/x $eax
display/1wx $rbp-4
```

The first command displays the register contents in hexadecimal.

The second displays the 32-bit memory value at address `rbp-4` in hexadecimal.

Manage automatic displays with:

```gdb
info display
undisplay 1
```

Local variable displays are meaningful only while the corresponding stack frame is active.

#### Inspecting byte order

```gdb
x/8xb 0x402020
```

Displays eight individual bytes in increasing memory-address order.

```gdb
x/1xg 0x402020
```

Displays the same eight bytes interpreted as one 64-bit hexadecimal value according to the target architecture's byte order.

Remember that inspecting raw bytes and inspecting the numerical value represented by those bytes are different operations.

### 10. Practical reverse engineering approach

From these introductory exercises, a useful workflow is:

1. Disassemble the relevant function.
2. Identify input collection and the corresponding variables.
3. Identify comparisons and conditional branches.
4. Isolate the instructions relevant to the calculation.
5. Reconstruct the arithmetic or logical expression.
6. Reproduce the computation in Python when useful.
7. Use GDB to verify assumptions if static analysis is insufficient.

The objective is not necessarily to explain every assembly instruction, but to understand enough of the program to reconstruct its relevant behaviour.
