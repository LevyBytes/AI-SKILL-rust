# `unknown_crate_types` lint (deny by default)

The `unknown_crate_types` lint detects an unknown crate type found in
a [`crate_type` attribute](../../../language/crate-types-and-linkage.md).

## Example

```rust,compile_fail
#![crate_type="lol"]
fn main() {}
```

This will produce:

```text
error: invalid `crate_type` value
 --> lint_example.rs:1:15
  |
1 | #![crate_type="lol"]
  |               ^^^^^ help: did you mean: `"lib"`
  |
  = note: `#[deny(unknown_crate_types)]` on by default
```

## Explanation

An unknown value give to the `crate_type` attribute is almost
certainly a mistake.

Source: [`deny-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/deny-by-default.html#unknown-crate-types).
