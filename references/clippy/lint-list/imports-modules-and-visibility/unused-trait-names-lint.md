# `clippy::unused_trait_names` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.83.0.

Message: use items that import a trait but only use it anonymously

## What it does

Checks for `use Trait` where the Trait is only used for its methods and not referenced by a path directly.

## Why is this bad?

Traits imported that aren't used directly can be imported anonymously with `use Trait as _`.
It is more explicit, avoids polluting the current scope with unused names and can be useful to show which imports are required for traits.

## Example

```rust,no_run
use std::fmt::Write;

fn main() {
    let mut s = String::new();
    let _ = write!(s, "hello, world!");
    println!("{s}");
}
```

Use instead:

```rust,no_run
use std::fmt::Write as _;

fn main() {
    let mut s = String::new();
    let _ = write!(s, "hello, world!");
    println!("{s}");
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`unused_trait_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/unused_trait_names.rs#L13).
