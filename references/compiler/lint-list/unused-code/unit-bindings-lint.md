# `unit_bindings` lint (allowed by default)

The `unit_bindings` lint detects cases where bindings are useless because they have
the unit type `()` as their inferred type. The lint is suppressed if the user explicitly
annotates the let binding with the unit type `()`, or if the let binding uses an underscore
wildcard pattern, i.e. `let _ = expr`, or if the binding is produced from macro expansions.

## Example

```rust,compile_fail
#![deny(unit_bindings)]

fn foo() {
    println!("do work");
}

pub fn main() {
    let x = foo(); // useless binding
}
```

This will produce:

```text
error: binding has unit type `()`
 --> lint_example.rs:8:5
  |
8 |     let x = foo(); // useless binding
  |     ^^^^-^^^^^^^^^
  |         |
  |         this pattern is inferred to be the unit type `()`
  |
note: the lint level is defined here
 --> lint_example.rs:1:9
  |
1 | #![deny(unit_bindings)]
  |         ^^^^^^^^^^^^^
```

## Explanation

Creating a local binding with the unit type `()` does not do much and can be a sign of a
user error, such as in this example:

```rust,no_run
fn main() {
    let mut x = [1, 2, 3];
    x[0] = 5;
    let y = x.sort(); // useless binding as `sort` returns `()` and not the sorted array.
    println!("{:?}", y); // prints "()"
}
```

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#unit-bindings).
