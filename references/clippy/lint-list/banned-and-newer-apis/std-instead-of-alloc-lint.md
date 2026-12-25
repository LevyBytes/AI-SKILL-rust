# `clippy::std_instead_of_alloc` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.64.0.

Message: type is imported from std when available in alloc

## What it does

Finds items imported through `std` when available through `alloc`.

## Why restrict this?

Crates which have `no_std` compatibility and require alloc may wish to ensure types are imported from
alloc to ensure disabling `std` does not cause the crate to fail to compile. This lint is also useful
for crates migrating to become `no_std` compatible.

## Example

```rust,no_run
use std::vec::Vec;
```

Use instead:

```rust,no_run
# extern crate alloc;
use alloc::vec::Vec;
```

Source: [`std_instead_of_core.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/std_instead_of_core.rs#L42).
