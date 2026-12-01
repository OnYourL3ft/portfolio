# Low-Level I/O in x86 Assembly

**Course:** CS 271, Computer Architecture and Assembly Language (Summer 2024), Project 6 · **Language:** x86 assembly (MASM, Irvine32 library)

A program that does by hand what high-level languages normally provide: reading numbers as text, validating them and converting them to integers, then doing arithmetic and converting the results back to text for display.

The user enters 10 signed integers. The program shows the numbers, their sum and their truncated average.

## What it shows

- **Manual string-to-integer conversion (`ReadVal`).** Reads input as an ASCII string, handles a leading `+` or `-` sign, checks every character is a digit, and builds the value one digit at a time (`value = value × 10 + digit`).
- **Input validation.** Rejects non-numeric characters and values outside the signed 32-bit range (−2,147,483,648 to 2,147,483,647), then asks the user to re-enter.
- **Manual integer-to-string conversion (`WriteVal`).** Repeatedly divides by 10, pushes each digit onto the stack, then pops them off to print in the correct order.
- **Macros.** `mGetString` and `mDisplayString` wrap the Irvine32 I/O calls.
- **Stack-frame discipline.** Every procedure receives its parameters on the stack (accessed through `EBP` offsets), saves and restores the registers it uses, and cleans up its own stack with `ret n`. Each procedure has a header comment listing its preconditions, postconditions, parameters and return values.
- **Signed arithmetic.** The sum uses accumulation and the average uses `cdq` and `idiv`.

## How to run

The program targets 32-bit Windows with MASM and the [Irvine32 library](http://asmirvine.com/) (as used in Kip Irvine's *Assembly Language for x86 Processors*). Build it in Visual Studio with the Irvine32 project template, then run it from the console.

## Example session (abbreviated)

```
Please enter a signed number: 156
Please enter a signed number: 51d6fd
ERROR: Input is not a valid signed integer or is too high.
Please enter a signed number: -186
...
You entered the following numbers:
156, -186, ...
The sum of your numbers is: ...
The truncated average of your numbers is: ...
```
