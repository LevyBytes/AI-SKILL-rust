# `String`: `into_boxed_str`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_boxed_str(self) -> Box<str>
```

`impl String`. Stable since 1.4.0.

Converts this `String` into a [`Box<str>`](../../../boxed/box-struct/box-struct.md).

Before doing the conversion, this method discards excess capacity like [`shrink_to_fit`](../capacity/shrink-to-fit-and-shrink-to.md#shrink_to_fit).
Note that this call may reallocate and copy the bytes of the string.

## Examples

```rust
let s = String::from("hello");

let b = s.into_boxed_str();
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2229).
