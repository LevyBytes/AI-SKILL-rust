# `std::num::ParseIntError` struct

```rust
pub struct ParseIntError { /* private fields */ }
```

`std::num::ParseIntError`, also `core::num::ParseIntError`. Stable since 1.0.0.

An error which can be returned when parsing an integer.

For example, this error is returned by the `from_str_radix()` functions
on the primitive integer types (such as [`i8::from_str_radix`](../primitive-types/integer-types/parsing-and-formatting/from-str-radix.md#from_str_radix))
and is used as the error type in their [`FromStr`](../str/from-str-trait.md) implementations.

## Potential causes

Among other causes, `ParseIntError` can be thrown because of leading or trailing whitespace
in the string e.g., when it is obtained from the standard input.
Using the [`str::trim()`](../primitive-types/str-type/trimming/trim.md) method ensures that no whitespace remains before parsing.

## Example

```rust
if let Err(e) = i32::from_str_radix("a12", 10) {
    println!("Failed conversion to i32: {e}");
}
```

## `kind`

```rust
#[must_use]
pub const fn kind(&self) -> &IntErrorKind
```

`impl ParseIntError`. Stable since 1.55.0; const since 1.82.0.

Outputs the detailed cause of parsing an integer failing.

## Trait implementations

```rust
impl Debug for ParseIntError
impl Clone for ParseIntError
impl StructuralPartialEq for ParseIntError
impl PartialEq for ParseIntError
impl Eq for ParseIntError
impl Display for ParseIntError
impl Error for ParseIntError
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/error.rs#L69).
