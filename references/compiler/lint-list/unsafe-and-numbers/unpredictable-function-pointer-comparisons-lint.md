# `unpredictable_function_pointer_comparisons` lint (warn by default)

The `unpredictable_function_pointer_comparisons` lint checks comparison
of function pointer as the operands.

## Example

```rust
fn a() {}
fn b() {}

let f: fn() = a;
let g: fn() = b;

let _ = f == g;
```

This will produce:

```text
warning: function pointer comparisons do not produce meaningful results since their addresses are not guaranteed to be unique
 --> lint_example.rs:8:9
  |
8 | let _ = f == g;
  |         ^^^^^^
  |
  = note: the address of the same function can vary between different codegen units
  = note: furthermore, different functions could have the same address after being merged together
  = note: for more information visit <https://doc.rust-lang.org/nightly/core/ptr/fn.fn_addr_eq.html>
  = note: `#[warn(unpredictable_function_pointer_comparisons)]` on by default
help: refactor your code, or use `std::ptr::fn_addr_eq` to suppress the lint
  |
8 - let _ = f == g;
8 + let _ = std::ptr::fn_addr_eq(f, g);
  |
```

## Explanation

Function pointers comparisons do not produce meaningful result since
they are never guaranteed to be unique and could vary between different
code generation units. Furthermore, different functions could have the
same address after being merged together.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unpredictable-function-pointer-comparisons).
