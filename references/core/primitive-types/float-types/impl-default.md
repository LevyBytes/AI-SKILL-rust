# Float types: `Default` is 0.0

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
impl Default for f64 {
    fn default() -> f64;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the default value of `0.0`

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L183).
