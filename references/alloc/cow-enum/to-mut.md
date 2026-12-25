# `Cow`: `to_mut`

```rust
pub fn to_mut(&mut self) -> &mut <B as ToOwned>::Owned
```

`impl<B: ?Sized + ToOwned> Cow<'_, B>`. Stable since 1.0.0.

Acquires a mutable reference to the owned form of the data.

Clones the data if it is not already owned.

## Examples

```rust
use std::borrow::Cow;

let mut cow = Cow::Borrowed("foo");
cow.to_mut().make_ascii_uppercase();

assert_eq!(
  cow,
  Cow::Owned(String::from("FOO")) as Cow<'_, str>
);
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L283).
