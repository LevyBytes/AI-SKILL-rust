# `clippy::std_instead_of_core` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.64.0.

Message: type is imported from std when available in core

## What it does

Finds items imported through `std` when available through `core`.

## Why restrict this?

Crates which have `no_std` compatibility may wish to ensure types are imported from core to ensure
disabling `std` does not cause the crate to fail to compile. This lint is also useful for crates
migrating to become `no_std` compatible.

## Example

```rust,no_run
use std::hash::Hasher;
```

Use instead:

```rust,no_run
use core::hash::Hasher;
```

Source: [`std_instead_of_core.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/std_instead_of_core.rs#L66).
