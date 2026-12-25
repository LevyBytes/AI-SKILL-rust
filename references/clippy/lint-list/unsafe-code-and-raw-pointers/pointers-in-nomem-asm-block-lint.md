# `clippy::pointers_in_nomem_asm_block` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.81.0.

Message: pointers in nomem asm block

## What it does

Checks if any pointer is being passed to an asm! block with `nomem` option.

## Why is this bad?

`nomem` forbids any reads or writes to memory and passing a pointer suggests
that either of those will happen.

## Example

```rust,no_run
fn f(p: *mut u32) {
    unsafe { core::arch::asm!("mov [{p}], 42", p = in(reg) p, options(nomem, nostack)); }
}
```

Use instead:

```rust,no_run
fn f(p: *mut u32) {
    unsafe { core::arch::asm!("mov [{p}], 42", p = in(reg) p, options(nostack)); }
}
```

Source: [`pointers_in_nomem_asm_block.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/pointers_in_nomem_asm_block.rs#L7).
