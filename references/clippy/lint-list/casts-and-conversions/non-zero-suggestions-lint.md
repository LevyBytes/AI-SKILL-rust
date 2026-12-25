# `clippy::non_zero_suggestions` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.83.0.

Message: suggests using `NonZero#` from `u#` or `i#` for more efficient and type-safe conversions

## What it does

Checks for conversions from `NonZero` types to regular integer types,
and suggests using `NonZero` types for the target as well.

## Why is this bad?

Converting from `NonZero` types to regular integer types and then back to `NonZero`
types is less efficient and loses the type-safety guarantees provided by `NonZero` types.
Using `NonZero` types consistently can lead to more optimized code and prevent
certain classes of errors related to zero values.

## Example

```rust,no_run
use std::num::{NonZeroU32, NonZeroU64};

fn example(x: u64, y: NonZeroU32) {
    // Bad: Converting NonZeroU32 to u64 unnecessarily
    let r1 = x / u64::from(y.get());
    let r2 = x % u64::from(y.get());
}
```

Use instead:

```rust,no_run
use std::num::{NonZeroU32, NonZeroU64};

fn example(x: u64, y: NonZeroU32) {
    // Good: Preserving the NonZero property
    let r1 = x / NonZeroU64::from(y);
    let r2 = x % NonZeroU64::from(y);
}
```

Source: [`non_zero_suggestions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_zero_suggestions.rs#L10).
