# `std::convert::TryFrom` trait

```rust
pub trait TryFrom<T>: Sized
```

`std::convert::TryFrom`, also `core::convert::TryFrom`. Stable since 1.34.0; const is nightly-only: `const_convert`.

Simple and safe type conversions that may fail in a controlled
way under some circumstances. It is the reciprocal of [`TryInto`](try-into-trait.md).

This is useful when you are doing a type conversion that may
trivially succeed but may also need special handling.
For example, there is no way to convert an [`i64`](../primitive-types/integer-types/signed-types.md) into an [`i32`](../primitive-types/integer-types/signed-types.md)
using the [`From`](from-trait/from-trait-and-method.md#from) trait, because an [`i64`](../primitive-types/integer-types/signed-types.md) may contain a value
that an [`i32`](../primitive-types/integer-types/signed-types.md) cannot represent and so the conversion would lose data.
This might be handled by truncating the [`i64`](../primitive-types/integer-types/signed-types.md) to an [`i32`](../primitive-types/integer-types/signed-types.md) or by
simply returning [`i32::MAX`](../primitive-types/integer-types/max.md#max), or by some other method.  The [`From`](from-trait/from-trait-and-method.md#from)
trait is intended for perfect conversions, so the `TryFrom` trait
informs the programmer when a type conversion could go bad and lets
them decide how to handle it.

## Generic Implementations

- `TryFrom<T> for U` implies [`TryInto`](try-into-trait.md)`<U> for T`
- [`try_from`](#try_from) is reflexive, which means that `TryFrom<T> for T`
is implemented and cannot fail -- the associated `Error` type for
calling `T::try_from()` on a value of type `T` is [`Infallible`](infallible-alias.md).
When the [`!`](../primitive-types/never-type/never-type.md) type is stabilized [`Infallible`](infallible-alias.md) and [`!`](../primitive-types/never-type/never-type.md) will be
equivalent.

Prefer using [`TryInto`](try-into-trait.md) over `TryFrom` when specifying trait bounds on a generic function
to ensure that types that only implement [`TryInto`](try-into-trait.md) can be used as well.

`TryFrom<T>` can be implemented as follows:

```rust
struct GreaterThanZero(i32);

impl TryFrom<i32> for GreaterThanZero {
    type Error = &'static str;

    fn try_from(value: i32) -> Result<Self, Self::Error> {
        if value <= 0 {
            Err("GreaterThanZero only accepts values greater than zero!")
        } else {
            Ok(GreaterThanZero(value))
        }
    }
}
```

## Examples

As described, [`i32`](../primitive-types/integer-types/signed-types.md) implements `TryFrom<`[`i64`](../primitive-types/integer-types/signed-types.md)`>`:

```rust
let big_number = 1_000_000_000_000i64;
// Silently truncates `big_number`, requires detecting
// and handling the truncation after the fact.
let smaller_number = big_number as i32;
assert_eq!(smaller_number, -727379968);

// Returns an error because `big_number` is too big to
// fit in an `i32`.
let try_smaller_number = i32::try_from(big_number);
assert!(try_smaller_number.is_err());

// Returns `Ok(3)`.
let try_successful_smaller_number = i32::try_from(3);
assert!(try_successful_smaller_number.is_ok());
```

## `Error`

```rust
type Error
```

Required. Stable since 1.34.0; const is nightly-only: `const_convert`.

The type returned in the event of a conversion error.

## `try_from`

```rust
fn try_from(value: T) -> Result<Self, Self::Error>
```

Required. Stable since 1.34.0; const is nightly-only: `const_convert`.

Performs the conversion.

Source: [`convert`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/mod.rs#L696).
