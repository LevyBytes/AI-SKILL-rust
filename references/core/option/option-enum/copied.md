# `Option`: `copied` for `Option<&T>` and `Option<&mut T>`

## `copied`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn copied(self) -> Option<T>
where
    T: Copy,
```

`impl<T> Option<&T>`. Stable since 1.35.0; const since 1.83.0.

Maps an `Option<&T>` to an `Option<T>` by copying the contents of the
option.

### Examples

```rust
let x = 12;
let opt_x = Some(&x);
assert_eq!(opt_x, Some(&12));
let copied = opt_x.copied();
assert_eq!(copied, Some(12));
```

## `copied` for `Option<&mut T>`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub const fn copied(self) -> Option<T>
where
    T: Copy,
```

`impl<T> Option<&mut T>`. Stable since 1.35.0; const since 1.83.0.

Maps an `Option<&mut T>` to an `Option<T>` by copying the contents of the
option.

### Examples

```rust
let mut x = 12;
let opt_x = Some(&mut x);
assert_eq!(opt_x, Some(&mut 12));
let copied = opt_x.copied();
assert_eq!(copied, Some(12));
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2135).
