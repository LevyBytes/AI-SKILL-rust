# `Option`: flattening nested references with `flatten_ref` and `flatten_mut`

## `flatten_ref`

```rust
pub const fn flatten_ref(self) -> Option<&'a T>
```

`impl<'a, T> Option<&'a Option<T>>`. Nightly-only: `option_reference_flattening`.

Converts from `Option<&Option<T>>` to `Option<&T>`.

### Examples

Basic usage:

```rust
#![feature(option_reference_flattening)]

let x: Option<&Option<u32>> = Some(&Some(6));
assert_eq!(Some(&6), x.flatten_ref());

let x: Option<&Option<u32>> = Some(&None);
assert_eq!(None, x.flatten_ref());

let x: Option<&Option<u32>> = None;
assert_eq!(None, x.flatten_ref());
```

## `flatten_ref` for `Option<&'a mut Option<T>>`

```rust
pub const fn flatten_ref(self) -> Option<&'a T>
```

`impl<'a, T> Option<&'a mut Option<T>>`. Nightly-only: `option_reference_flattening`.

Converts from `Option<&mut Option<T>>` to `&Option<T>`.

### Examples

Basic usage:

```rust
#![feature(option_reference_flattening)]

let y = &mut Some(6);
let x: Option<&mut Option<u32>> = Some(y);
assert_eq!(Some(&6), x.flatten_ref());

let y: &mut Option<u32> = &mut None;
let x: Option<&mut Option<u32>> = Some(y);
assert_eq!(None, x.flatten_ref());

let x: Option<&mut Option<u32>> = None;
assert_eq!(None, x.flatten_ref());
```

## `flatten_mut`

```rust
pub const fn flatten_mut(self) -> Option<&'a mut T>
```

`impl<'a, T> Option<&'a mut Option<T>>`. Nightly-only: `option_reference_flattening`.

Converts from `Option<&mut Option<T>>` to `Option<&mut T>`.

### Examples

Basic usage:

```rust
#![feature(option_reference_flattening)]

let y: &mut Option<u32> = &mut Some(6);
let x: Option<&mut Option<u32>> = Some(y);
assert_eq!(Some(&mut 6), x.flatten_mut());

let y: &mut Option<u32> = &mut None;
let x: Option<&mut Option<u32>> = Some(y);
assert_eq!(None, x.flatten_mut());

let x: Option<&mut Option<u32>> = None;
assert_eq!(None, x.flatten_mut());
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2971).
