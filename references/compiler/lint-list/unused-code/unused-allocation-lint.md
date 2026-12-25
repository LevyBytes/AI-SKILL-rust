# `unused_allocation` lint (warn by default)

The `unused_allocation` lint detects unnecessary allocations that can
be eliminated.

## Example

```rust
fn main() {
    let a = Box::new([1, 2, 3]).len();
}
```

This will produce:

```text
warning: unnecessary allocation, use `&` instead
 --> lint_example.rs:2:13
  |
2 |     let a = Box::new([1, 2, 3]).len();
  |             ^^^^^^^^^^^^^^^^^^^
  |
  = note: `#[warn(unused_allocation)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

When a `box` expression is immediately coerced to a reference, then
the allocation is unnecessary, and a reference (using `&` or `&mut`)
should be used instead to avoid the allocation.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-allocation).
