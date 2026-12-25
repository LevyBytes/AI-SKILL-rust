# `Option`: `unzip`

```rust
pub fn unzip(self) -> (Option<T>, Option<U>)
```

`impl<T, U> Option<(T, U)>`. Stable since 1.66.0.

Unzips an option containing a tuple of two options.

If `self` is `Some((a, b))` this method returns `(Some(a), Some(b))`.
Otherwise, `(None, None)` is returned.

## Examples

```rust
let x = Some((1, "hi"));
let y = None::<(u8, u32)>;

assert_eq!(x.unzip(), (Some(1), Some("hi")));
assert_eq!(y.unzip(), (None, None));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2111).
