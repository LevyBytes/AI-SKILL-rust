# `core::panicking`: `panic_fmt`, `panic_nounwind_fmt` and `const_panic_fmt`

## `panic_fmt`

```rust
pub const fn panic_fmt(fmt: Arguments<'_>) -> !
```

`core::panicking::panic_fmt`. Nightly-only: `panic_internals`.

The entry point for panicking with a formatted message.

This is designed to reduce the amount of code required at the call
site as much as possible (so that `panic!()` has as low an impact
on (e.g.) the inlining of other functions as possible), by moving
the actual formatting into this shared place.

## `panic_nounwind_fmt`

```rust
pub const fn panic_nounwind_fmt(fmt: Arguments<'_>, force_no_backtrace: bool) -> !
```

`core::panicking::panic_nounwind_fmt`. Nightly-only: `panic_internals`.

Like `panic_fmt`, but for non-unwinding panics.

Has to be a separate function so that it can carry the `rustc_nounwind` attribute.

## `const_panic_fmt`

```rust
pub const fn const_panic_fmt(fmt: Arguments<'_>) -> !
```

`core::panicking::const_panic_fmt`. Nightly-only: `panic_internals`.

This function is used instead of panic_fmt in const eval.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L60).
