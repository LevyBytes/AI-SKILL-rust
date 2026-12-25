# `core::panicking`: `panic_display`, `unreachable_display` and `panic_str_2015`

## `unreachable_display`

```rust
pub fn unreachable_display<T: Display>(x: &T) -> !
```

`core::panicking::unreachable_display`. Nightly-only: `panic_internals`.

## `panic_str_2015`

```rust
pub const fn panic_str_2015(expr: &str) -> !
```

`core::panicking::panic_str_2015`. Nightly-only: `panic_internals`.

This exists solely for the 2015 edition `panic!` macro to trigger
a lint on `panic!(my_str_variable);`.

## `panic_display`

```rust
pub const fn panic_display<T: Display>(x: &T) -> !
```

`core::panicking::panic_display`. Nightly-only: `panic_internals`.

Source: [`panicking.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/panicking.rs#L239).
