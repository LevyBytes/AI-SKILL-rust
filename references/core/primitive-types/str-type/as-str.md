# `str`: `as_str`

```rust
pub const fn as_str(&self) -> &str
```

`impl str`. Nightly-only: `str_as_str`.

Returns the same string as a string slice `&str`.

This method is redundant when used directly on `&str`, but
it helps dereferencing other string-like types to string slices,
for example references to `Box<str>` or `Arc<str>`.

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L3269).
