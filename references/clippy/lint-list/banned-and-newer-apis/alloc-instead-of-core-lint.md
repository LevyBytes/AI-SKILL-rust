# `clippy::alloc_instead_of_core` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.64.0.

Message: type is imported from alloc when available in core

## What it does

Finds items imported through `alloc` when available through `core`.

## Why restrict this?

Crates which have `no_std` compatibility and may optionally require alloc may wish to ensure types are
imported from core to ensure disabling `alloc` does not cause the crate to fail to compile. This lint
is also useful for crates migrating to become `no_std` compatible.

## Known problems

The lint is only partially aware of the required MSRV for items that were originally in `std` but moved
to `core`.

## Example

```rust,no_run
# extern crate alloc;
use alloc::slice::from_ref;
```

Use instead:

```rust,no_run
use core::slice::from_ref;
```

Source: [`std_instead_of_core.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/std_instead_of_core.rs#L14).
