# `unused_must_use` lint (warn by default)

The `unused_must_use` lint detects unused result of a type flagged as
`#[must_use]`.

## Example

```rust
fn returns_result() -> Result<(), ()> {
    Ok(())
}

fn main() {
    returns_result();
}
```

This will produce:

```text
warning: unused `Result` that must be used
 --> lint_example.rs:6:5
  |
6 |     returns_result();
  |     ^^^^^^^^^^^^^^^^
  |
  = note: this `Result` may be an `Err` variant, which should be handled
  = note: `#[warn(unused_must_use)]` (part of `#[warn(unused)]`) on by default
help: use `let _ = ...` to ignore the resulting value
  |
6 |     let _ = returns_result();
  |     +++++++
```

## Explanation

The `#[must_use]` attribute is an indicator that it is a mistake to
ignore the value. See [the reference](../../../language/attributes/diagnostics/must-use-syntax-messages-and-types.md) for more details.

Source: [`warn-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/warn-by-default.html#unused-must-use).
