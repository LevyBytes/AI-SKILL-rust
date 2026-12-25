# `Option`: `cloned` for `Option<&T>` and `Option<&mut T>`

## `cloned`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn cloned(self) -> Option<T>
where
    T: Clone,
```

`impl<T> Option<&T>`. Stable since 1.0.0.

Maps an `Option<&T>` to an `Option<T>` by cloning the contents of the
option.

### Examples

```rust
let x = 12;
let opt_x = Some(&x);
assert_eq!(opt_x, Some(&12));
let cloned = opt_x.cloned();
assert_eq!(cloned, Some(12));
```

## `cloned` for `Option<&mut T>`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn cloned(self) -> Option<T>
where
    T: Clone,
```

`impl<T> Option<&mut T>`. Stable since 1.26.0.

Maps an `Option<&mut T>` to an `Option<T>` by cloning the contents of the
option.

### Examples

```rust
let mut x = 12;
let opt_x = Some(&mut x);
assert_eq!(opt_x, Some(&mut 12));
let cloned = opt_x.cloned();
assert_eq!(cloned, Some(12));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2162).
