# `ptr_to_integer_transmute_in_consts` lint (warn by default)

The `ptr_to_integer_transmute_in_consts` lint detects pointer to integer
transmute in const functions and associated constants.

## Example

```rust
const fn foo(ptr: *const u8) -> usize {
   unsafe {
       std::mem::transmute::<*const u8, usize>(ptr)
   }
}
```

This will produce:

```text
warning: pointers cannot be transmuted to integers during const eval
 --> lint_example.rs:4:8
  |
4 |        std::mem::transmute::<*const u8, usize>(ptr)
  |        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  |
  = note: at compile-time, pointers do not have an integer value
  = note: avoiding this restriction via `union` or raw pointers leads to compile-time undefined behavior
  = help: for more information, see https://doc.rust-lang.org/std/mem/fn.transmute.html
  = note: `#[warn(ptr_to_integer_transmute_in_consts)]` on by default
```

## Explanation

Transmuting pointers to integers in a `const` context is undefined behavior.
Any attempt to use the resulting integer will abort const-evaluation.

But sometimes the compiler might not emit an error for pointer to integer transmutes
inside const functions and associated consts because they are evaluated only when referenced.
Therefore, this lint serves as an extra layer of defense to prevent any undefined behavior
from compiling without any warnings or errors.

See [std::mem::transmute](../../../core/intrinsics/transmute/transmute-function.md) in the reference for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#ptr-to-integer-transmute-in-consts).
