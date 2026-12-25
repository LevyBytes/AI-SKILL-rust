# `clippy::to_string_trait_impl` (style)

Group: `clippy::style`. Default level: warn. Added in: 1.78.0.

Message: check for direct implementations of `ToString`

## What it does

Checks for direct implementations of `ToString`.

## Why is this bad?

This trait is automatically implemented for any type which implements the `Display` trait.
As such, `ToString` shouldn’t be implemented directly: `Display` should be implemented instead,
and you get the `ToString` implementation for free.

## Example

```rust,no_run
struct Point {
  x: usize,
  y: usize,
}

impl ToString for Point {
  fn to_string(&self) -> String {
    format!("({}, {})", self.x, self.y)
  }
}
```

Use instead:

```rust,no_run
struct Point {
  x: usize,
  y: usize,
}

impl std::fmt::Display for Point {
  fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
    write!(f, "({}, {})", self.x, self.y)
  }
}
```

Source: [`to_string_trait_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/to_string_trait_impl.rs#L6).
