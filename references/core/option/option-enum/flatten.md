# `Option`: `flatten`

```rust
pub const fn flatten(self) -> Option<T>
```

`impl<T> Option<Option<T>>`. Stable since 1.40.0; const since 1.83.0.

Converts from `Option<Option<T>>` to `Option<T>`.

## Examples

Basic usage:

```rust
let x: Option<Option<u32>> = Some(Some(6));
assert_eq!(Some(6), x.flatten());

let x: Option<Option<u32>> = Some(None);
assert_eq!(None, x.flatten());

let x: Option<Option<u32>> = None;
assert_eq!(None, x.flatten());
```

Flattening only removes one level of nesting at a time:

```rust
let x: Option<Option<Option<u32>>> = Some(Some(Some(6)));
assert_eq!(Some(Some(6)), x.flatten());
assert_eq!(Some(6), x.flatten().flatten());
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2941).
