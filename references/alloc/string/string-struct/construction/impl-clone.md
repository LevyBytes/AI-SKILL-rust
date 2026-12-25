# `String`: overwriting with `clone_from`

```rust
impl Clone for String {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

Clones the contents of `source` into `self`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible.

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2428).
