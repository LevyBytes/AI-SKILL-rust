# `std::num::Complex` struct

```rust
#[repr(C)]
pub struct Complex<T> {
    pub re: T,
    pub im: T,
}
```

`std::num::Complex`, also `core::num::Complex`. Nightly-only: `complex_numbers`.

A complex number.

## Fields

- **`re: T`**: The real component.
- **`im: T`**: The imaginary component.

## `new`

```rust
#[must_use]
pub const fn new(re: T, im: T) -> Complex<T>
```

`impl<T> Complex<T>`. Nightly-only: `complex_numbers`.

Create a new complex number from a real and imaginary component.

## `conjugate`

```rust
#[must_use]
pub fn conjugate(self) -> Self
```

`impl<T> Complex<T> where T: Neg<Output = T>`. Nightly-only: `complex_numbers`.

The complex conjugate of a complex number.

The conjugate of `a + bi` is `a - bi`: the imaginary component is negated.
Geometrically, this is a reflection across the real axis.

## `Neg` for `Complex<T>`

```rust
impl<T: Neg> Neg for Complex<T> {
    fn neg(self) -> Self::Output;
}
```

Nightly-only: `complex_numbers`.

Negate a complex number.

The negation of `a + bi` is `-a - bi`: both components are negated.
Geometrically this is a rotation of 180°.

## Trait implementations

```rust
impl<T: Clone> Clone for Complex<T>
impl<T: Copy> Copy for Complex<T>
impl<T: Debug> Debug for Complex<T>
impl<T: PartialEq> StructuralPartialEq for Complex<T>
impl<T: PartialEq> PartialEq for Complex<T>
impl<T: Eq> Eq for Complex<T>
impl<T: Default> Default for Complex<T>
impl<T: Neg> Neg for Complex<T>
impl<T: Add> Add for Complex<T>
impl<T: Add<Output = T>> Add<T> for Complex<T>
impl<T: Sub> Sub for Complex<T>
impl<T: Sub<Output = T>> Sub<T> for Complex<T>
```

Source: [`complex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/complex.rs#L8).
