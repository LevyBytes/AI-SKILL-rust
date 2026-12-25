# `unused_mut` lint (warn by default)

The `unused_mut` lint detects mut variables which don't need to be
mutable.

## Example

```rust
let mut x = 5;
```

This will produce:

```text
warning: variable does not need to be mutable
 --> lint_example.rs:2:5
  |
2 | let mut x = 5;
  |     ----^
  |     |
  |     help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` (part of `#[warn(unused)]`) on by default
```

## Explanation

The preferred style is to only mark variables as `mut` if it is
required.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-mut).
