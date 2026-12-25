# Integer types: the default value 0 with `Default`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `Default`

```rust
impl Default for i64 {
    fn default() -> i64;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns the default value of `0`

Source: [`default.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/default.rs#L177), [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs).
