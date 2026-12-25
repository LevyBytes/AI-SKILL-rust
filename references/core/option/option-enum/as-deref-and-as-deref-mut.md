# `Option`: `as_deref` and `as_deref_mut`

## `as_deref`

```rust
pub fn as_deref(&self) -> Option<&T::Target>
where
    T: Deref,
```

`impl<T> Option<T>`. Stable since 1.40.0; const is nightly-only: `const_convert`.

Converts from `Option<T>` (or `&Option<T>`) to `Option<&T::Target>`.

Leaves the original Option in-place, creating a new one with a reference
to the original one, additionally coercing the contents via [`Deref`](../../ops/deref-trait/deref-trait-and-example.md#deref).

### Examples

```rust
let x: Option<String> = Some("hey".to_owned());
assert_eq!(x.as_deref(), Some("hey"));

let x: Option<String> = None;
assert_eq!(x.as_deref(), None);
```

## `as_deref_mut`

```rust
pub fn as_deref_mut(&mut self) -> Option<&mut T::Target>
where
    T: DerefMut,
```

`impl<T> Option<T>`. Stable since 1.40.0; const is nightly-only: `const_convert`.

Converts from `Option<T>` (or `&mut Option<T>`) to `Option<&mut T::Target>`.

Leaves the original `Option` in-place, creating a new one containing a mutable reference to
the inner type's [`Deref::Target`](../../ops/deref-trait/deref-trait-and-example.md#target) type.

### Examples

```rust
let mut x: Option<String> = Some("hey".to_owned());
assert_eq!(x.as_deref_mut().map(|x| {
    x.make_ascii_uppercase();
    x
}), Some("HEY".to_owned().as_mut_str()));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L1388).
