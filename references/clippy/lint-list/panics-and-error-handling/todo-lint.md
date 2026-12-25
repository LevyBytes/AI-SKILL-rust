# `clippy::todo` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.40.0.

Message: `todo!` should not be present in production code

## What it does

Checks for usage of `todo!`.

## Why restrict this?

The `todo!` macro indicates the presence of unfinished code,
so it should not be present in production code.

## Example

```rust,no_run
todo!();
```

Finish the implementation, or consider marking it as explicitly unimplemented.

```rust,no_run
unimplemented!();
```

Source: [`panic_unimplemented.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/panic_unimplemented.rs#L38).
