# `clippy::transmute_int_to_non_zero` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.69.0.

Message: transmutes from an integer to a non-zero wrapper

## What it does

Checks for transmutes from `T` to `NonZero<T>`, and suggests the `new_unchecked`
method instead.

## Why is this bad?

Transmutes work on any types and thus might cause unsoundness when those types change
elsewhere. `new_unchecked` only works for the appropriate types instead.

## Example

```rust,no_run
# use core::num::NonZero;
let _: NonZero<u32> = unsafe { std::mem::transmute(123) };
```

Use instead:

```rust,no_run
# use core::num::NonZero;
let _: NonZero<u32> = unsafe { NonZero::new_unchecked(123) };
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L212).
