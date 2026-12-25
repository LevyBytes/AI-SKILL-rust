# `OsString`: `leak`

```rust
pub fn leak<'a>(self) -> &'a mut OsStr
```

`impl OsString`. Stable since 1.89.0.

Consumes and leaks the `OsString`, returning a mutable reference to the contents,
`&'a mut OsStr`.

[Lifetime of the leaked reference, and the memory it keeps](../../../path/path-buf-struct/leak.md).

It does not reallocate or shrink the `OsString`, so the leaked allocation may include
unused capacity that is not part of the returned slice. If you want to discard excess
capacity, call [`into_boxed_os_str`](into-boxed-os-str.md), and then [`Box::leak`](../../../../alloc/boxed/box-struct/raw-pointers/leak.md) instead.
However, keep in mind that trimming the capacity may result in a reallocation and copy.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L566).
