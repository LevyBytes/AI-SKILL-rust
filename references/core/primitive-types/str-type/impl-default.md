# `str`: `Default` for `&str` and `&mut str`

## `Default` for `&str`

```rust
impl Default for &str {
    fn default() -> Self;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty str

## `Default` for `&mut str`

```rust
impl Default for &mut str {
    fn default() -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_default`.

Creates an empty mutable str

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3285).
