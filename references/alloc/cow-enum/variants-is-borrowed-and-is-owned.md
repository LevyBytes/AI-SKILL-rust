# `Cow`: the variants `Borrowed` and `Owned`, `is_borrowed` and `is_owned`

## Variants

- **`Borrowed`**: Borrowed data.
- **`Owned`**: Owned data.

## `is_borrowed`

```rust
pub const fn is_borrowed(c: &Self) -> bool
```

`impl<B: ?Sized + ToOwned> Cow<'_, B>`. Nightly-only: `cow_is_borrowed`.

Returns true if the data is borrowed, i.e. if `to_mut` would require additional work.

Note: this is an associated function, which means that you have to call
it as `Cow::is_borrowed(&c)` instead of `c.is_borrowed()`. This is so
that there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(cow_is_borrowed)]
use std::borrow::Cow;

let cow = Cow::Borrowed("moo");
assert!(Cow::is_borrowed(&cow));

let bull: Cow<'_, str> = Cow::Owned("...moo?".to_string());
assert!(!Cow::is_borrowed(&bull));
```

## `is_owned`

```rust
pub const fn is_owned(c: &Self) -> bool
```

`impl<B: ?Sized + ToOwned> Cow<'_, B>`. Nightly-only: `cow_is_borrowed`.

Returns true if the data is owned, i.e. if `to_mut` would be a no-op.

Note: this is an associated function, which means that you have to call
it as `Cow::is_owned(&c)` instead of `c.is_owned()`. This is so that
there is no conflict with a method on the inner type.

### Examples

```rust
#![feature(cow_is_borrowed)]
use std::borrow::Cow;

let cow: Cow<'_, str> = Cow::Owned("moo".to_string());
assert!(Cow::is_owned(&cow));

let bull = Cow::Borrowed("...moo?");
assert!(!Cow::is_owned(&bull));
```

Source: [`borrow.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/borrow.rs#L169).
