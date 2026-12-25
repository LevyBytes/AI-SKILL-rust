# `String`: `leak`

```rust
pub fn leak<'a>(self) -> &'a mut str
```

`impl String`. Stable since 1.72.0.

Consumes and leaks the `String`, returning a mutable reference to the contents,
`&'a mut str`.

[Lifetime of the leaked reference, and the memory it keeps](../../../../std/path/path-buf-struct/leak.md).

It does not reallocate or shrink the `String`, so the leaked allocation may include unused
capacity that is not part of the returned slice. If you want to discard excess capacity,
call [`into_boxed_str`](into-boxed-str.md), and then [`Box::leak`](../../../boxed/box-struct/raw-pointers/leak.md) instead. However, keep in mind that
trimming the capacity may result in a reallocation and copy.

## Examples

```rust
let x = String::from("bucket");
let static_ref: &'static mut str = x.leak();
assert_eq!(static_ref, "bucket");
# // FIXME(https://github.com/rust-lang/miri/issues/3670):
# // use -Zmiri-disable-leak-check instead of unleaking in tests meant to leak.
# drop(unsafe { Box::from_raw(static_ref) });
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2261).
