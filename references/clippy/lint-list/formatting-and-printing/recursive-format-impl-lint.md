# `clippy::recursive_format_impl` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.48.0.

Message: Format trait method called while implementing the same Format trait

## What it does

Checks for format trait implementations (e.g. `Display`) with a recursive call to itself
which uses `self` as a parameter.
This is typically done indirectly with the `write!` macro or with `to_string()`.

## Why is this bad?

This will lead to infinite recursion and a stack overflow.

## Example

```rust,no_run
use std::fmt;

struct Structure(i32);
impl fmt::Display for Structure {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.to_string())
    }
}

```

Use instead:

```rust,no_run
use std::fmt;

struct Structure(i32);
impl fmt::Display for Structure {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.0)
    }
}
```

## Past names

- `clippy::to_string_in_display`

Source: [`format_impl.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_impl.rs#L53).
