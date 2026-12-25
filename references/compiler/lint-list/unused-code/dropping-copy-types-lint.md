# `dropping_copy_types` lint (warn by default)

The `dropping_copy_types` lint checks for calls to `std::mem::drop`
and `std::ptr::drop_in_place` where the dropped value implements the `Copy` trait.

## Example

```rust
let x: i32 = 42; // i32 implements Copy
std::mem::drop(x); // A copy of x is passed to the function, leaving the
                   // original unaffected
```

This will produce:

```text
warning: calls to `std::mem::drop` with a value that implements `Copy` does nothing
 --> lint_example.rs:3:1
  |
3 | std::mem::drop(x); // A copy of x is passed to the function, leaving the
  | ^^^^^^^^^^^^^^^-^
  |                |
  |                argument has type `i32`
  |
  = note: `#[warn(dropping_copy_types)]` on by default
help: use `let _ = ...` to ignore the expression or result
  |
3 - std::mem::drop(x); // A copy of x is passed to the function, leaving the
3 + let _ = x; // A copy of x is passed to the function, leaving the
  |
```

## Explanation

Calling `std::mem::drop` [does nothing for types that
implement Copy](../../../core/mem/drop-function.md), since the
value will be copied and moved into the function on invocation.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#dropping-copy-types).
