# `array`: `each_ref` and `each_mut`

## `each_ref`

```rust
pub const fn each_ref(&self) -> [&T; N]
```

`impl<T, const N: usize> [T; N]`. Stable since 1.77.0; const since 1.91.0.

Borrows each element and returns an array of references with the same
size as `self`.

### Example

```rust
let floats = [3.1, 2.7, -1.0];
let float_refs: [&f64; 3] = floats.each_ref();
assert_eq!(float_refs, [&3.1, &2.7, &-1.0]);
```

This method is particularly useful if combined with other methods, like
[`map`](map.md). This way, you can avoid moving the original
array if its elements are not [`Copy`](../../marker/copy-trait/copy-trait.md).

```rust
let strings = ["Ferris".to_string(), "♥".to_string(), "Rust".to_string()];
let is_ascii = strings.each_ref().map(|s| s.is_ascii());
assert_eq!(is_ascii, [true, false, true]);

// We can still access the original array: it has not been moved.
assert_eq!(strings.len(), 3);
```

## `each_mut`

```rust
pub const fn each_mut(&mut self) -> [&mut T; N]
```

`impl<T, const N: usize> [T; N]`. Stable since 1.77.0; const since 1.91.0.

Borrows each element mutably and returns an array of mutable references
with the same size as `self`.

### Example

```rust

let mut floats = [3.1, 2.7, -1.0];
let float_refs: [&mut f64; 3] = floats.each_mut();
*float_refs[0] = 0.0;
assert_eq!(float_refs, [&mut 0.0, &mut 2.7, &mut -1.0]);
assert_eq!(floats, [0.0, 2.7, -1.0]);
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L705).
