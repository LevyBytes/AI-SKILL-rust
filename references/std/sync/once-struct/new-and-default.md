# `Once`: `new` and `Default`

## `new`

```rust
#[must_use]
pub const fn new() -> Once
```

`impl Once`. Stable since 1.2.0; const since 1.32.0.

Creates a new `Once` value.

## `Default` for `Once`

```rust
impl Default for Once {
    fn default() -> Once;
}
```

Stable since 1.100.0; const is nightly-only: `const_default`.

Creates a new `Once` value, same as [`Once::new`](#new).

Source: [`once.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once.rs#L84).
