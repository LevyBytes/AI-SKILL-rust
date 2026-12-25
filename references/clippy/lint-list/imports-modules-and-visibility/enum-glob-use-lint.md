# `clippy::enum_glob_use` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: use items that import all variants of an enum

## What it does

Checks for `use Enum::*`.

## Why is this bad?

It is usually better style to use the prefixed name of
an enumeration variant, rather than importing variants.

## Known problems

Old-style enumerations that prefix the variants are
still around.

## Example

```rust,no_run
use std::cmp::Ordering::*;

# fn foo(_: std::cmp::Ordering) {}
foo(Less);
```

Use instead:

```rust,no_run
use std::cmp::Ordering;

# fn foo(_: Ordering) {}
foo(Ordering::Less)
```

Source: [`wildcard_imports.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/wildcard_imports.rs#L15).
