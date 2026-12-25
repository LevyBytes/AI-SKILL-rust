# `OsString`: `clone_from`

```rust
impl Clone for OsString {
    fn clone_from(&mut self, source: &Self);
}
```

Stable since 1.0.0.

Clones the contents of `source` into `self`.

This method is preferred over simply assigning `source.clone()` to `self`,
as it avoids reallocation if possible.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L696).
