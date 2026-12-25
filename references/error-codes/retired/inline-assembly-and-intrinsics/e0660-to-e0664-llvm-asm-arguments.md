# Retired error codes for `llvm_asm!` arguments: E0660, E0661, E0662, E0663 and E0664

## Retired error code E0660

### Note: this error code is no longer emitted by the compiler.

The argument to the `llvm_asm` macro is not well-formed.

Erroneous code example:

```rust,ignore
llvm_asm!("nop" "nop");
```

## Retired error code E0661

### Note: this error code is no longer emitted by the compiler.

An invalid syntax was passed to the second argument of an `llvm_asm` macro line.

Erroneous code example:

```rust,ignore
let a;
llvm_asm!("nop" : "r"(a));
```

## Retired error code E0662

### Note: this error code is no longer emitted by the compiler.

An invalid input operand constraint was passed to the `llvm_asm` macro
(third line).

Erroneous code example:

```rust,ignore
llvm_asm!("xor %eax, %eax"
          :
          : "=test"("a")
         );
```

## Retired error code E0663

### Note: this error code is no longer emitted by the compiler.

An invalid input operand constraint was passed to the `llvm_asm` macro
(third line).

Erroneous code example:

```rust,ignore
llvm_asm!("xor %eax, %eax"
          :
          : "+test"("a")
         );
```

## Retired error code E0664

### Note: this error code is no longer emitted by the compiler.

A clobber was surrounded by braces in the `llvm_asm` macro.

Erroneous code example:

```rust,ignore
llvm_asm!("mov $$0x200, %eax"
          :
          :
          : "{eax}"
         );
```

Source: [`E0660.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0660.html), [`E0661.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0661.html), [`E0662.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0662.html), [`E0663.md`](https://doc.rust-lang.org/1.100.1/error_codes/E0663.html) and 1 more error code pages.
