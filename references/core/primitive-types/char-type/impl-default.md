# `char`: `Default` is `'\0'`

```rust
impl Default for char {
    fn default() -> char;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the default value of `\x00`

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L166).
