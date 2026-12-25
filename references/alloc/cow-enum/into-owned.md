# `Cow`: `into_owned`

```rust
pub fn into_owned(self) -> <B as ToOwned>::Owned
```

`impl<B: ?Sized + ToOwned> Cow<'_, B>`. Stable since 1.0.0.

Extracts the owned data.

Clones the data if it is not already owned.

## Examples

Calling `into_owned` on a `Cow::Borrowed` returns a clone of the borrowed data:

```rust
use std::borrow::Cow;

let s = "Hello world!";
let cow = Cow::Borrowed(s);

assert_eq!(
  cow.into_owned(),
  String::from(s)
);
```

Calling `into_owned` on a `Cow::Owned` returns the owned data. The data is moved out of the
`Cow` without being cloned.

```rust
use std::borrow::Cow;

let s = "Hello world!";
let cow: Cow<'_, str> = Cow::Owned(String::from(s));

assert_eq!(
  cow.into_owned(),
  String::from(s)
);
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L331).
