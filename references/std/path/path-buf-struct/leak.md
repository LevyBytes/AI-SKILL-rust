# `PathBuf`: `leak`

```rust
pub fn leak<'a>(self) -> &'a mut Path
```

`impl PathBuf`. Stable since 1.89.0.

Consumes and leaks the `PathBuf`, returning a mutable reference to the contents,
`&'a mut Path`.

The caller has free choice over the returned lifetime, including 'static.
Indeed, this function is ideally used for data that lives for the remainder of
the program's life, as dropping the returned reference will cause a memory leak.

It does not reallocate or shrink the `PathBuf`, so the leaked allocation may include
unused capacity that is not part of the returned slice. If you want to discard excess
capacity, call [`into_boxed_path`](into-boxed-path.md), and then [`Box::leak`](../../../alloc/boxed/box-struct/raw-pointers/leak.md) instead.
However, keep in mind that trimming the capacity may result in a reallocation and copy.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1295).
