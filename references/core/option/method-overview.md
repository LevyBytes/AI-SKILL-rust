# `Option` method overview: querying, references, extracting and transforming

## Method overview

In addition to working with pattern matching, [`Option`](option-enum/option-enum.md) provides a wide
variety of different methods.

## Querying the variant

The [`is_some`](option-enum/is-some-and-is-none.md#is_some) and [`is_none`](option-enum/is-some-and-is-none.md#is_none) methods return [`true`](../primitive-types/bool-type/bool-type.md) if the [`Option`](option-enum/option-enum.md)
is [`Some`](option-enum/option-enum.md) or [`None`](option-enum/option-enum.md), respectively.

The [`is_some_and`](option-enum/predicate-tests-is-some-and-is-none-or.md#is_some_and) and [`is_none_or`](option-enum/predicate-tests-is-some-and-is-none-or.md#is_none_or) methods apply the provided function
to the contents of the [`Option`](option-enum/option-enum.md) to produce a boolean value.
If this is [`None`](option-enum/option-enum.md) then a default result is returned instead without executing the function.

## Adapters for working with references

* [`as_ref`](option-enum/as-ref-and-as-mut.md#as_ref) converts from [`&Option<T>`](../primitive-types/reference-type/reference-type.md) to [`Option<&T>`](option-enum/option-enum.md)
* [`as_mut`](option-enum/as-ref-and-as-mut.md#as_mut) converts from [`&mut Option<T>`](../primitive-types/reference-type/reference-type.md) to [`Option<&mut T>`](option-enum/option-enum.md)
* [`as_deref`](option-enum/as-deref-and-as-deref-mut.md#as_deref) converts from [`&Option<T>`](../primitive-types/reference-type/reference-type.md) to
  [`Option<&T::Target>`](option-enum/option-enum.md)
* [`as_deref_mut`](option-enum/as-deref-and-as-deref-mut.md#as_deref_mut) converts from [`&mut Option<T>`](../primitive-types/reference-type/reference-type.md) to
  [`Option<&mut T::Target>`](option-enum/option-enum.md)
* [`as_pin_ref`](option-enum/as-pin-ref-and-as-pin-mut.md#as_pin_ref) converts from [`Pin<&Option<T>>`](../pin/pin-struct/pin-struct.md) to
  [`Option<Pin<&T>>`](option-enum/option-enum.md)
* [`as_pin_mut`](option-enum/as-pin-ref-and-as-pin-mut.md#as_pin_mut) converts from [`Pin<&mut Option<T>>`](../pin/pin-struct/pin-struct.md) to
  [`Option<Pin<&mut T>>`](option-enum/option-enum.md)
* [`as_slice`](option-enum/as-slice-and-as-mut-slice.md#as_slice) returns a one-element slice of the contained value, if any.
  If this is [`None`](option-enum/option-enum.md), an empty slice is returned.
* [`as_mut_slice`](option-enum/as-slice-and-as-mut-slice.md#as_mut_slice) returns a mutable one-element slice of the contained value, if any.
  If this is [`None`](option-enum/option-enum.md), an empty slice is returned.

## Extracting the contained value

These methods extract the contained value in an [`Option<T>`](option-enum/option-enum.md) when it
is the [`Some`](option-enum/option-enum.md) variant. If the [`Option`](option-enum/option-enum.md) is [`None`](option-enum/option-enum.md):

* [`expect`](option-enum/expect.md) panics with a provided custom message
* [`unwrap`](option-enum/unwrap.md) panics with a generic message
* [`unwrap_or`](option-enum/unwrap-with-a-default.md#unwrap_or) returns the provided default value
* [`unwrap_or_default`](option-enum/unwrap-with-a-default.md#unwrap_or_default) returns the default value of the type `T`
  (which must implement the [`Default`](../default-trait/default-trait.md) trait)
* [`unwrap_or_else`](option-enum/unwrap-with-a-default.md#unwrap_or_else) returns the result of evaluating the provided
  function
* [`unwrap_unchecked`](option-enum/unwrap-unchecked.md) produces *[undefined behavior](../../language/unsafety/behavior-considered-undefined.md)*

## Transforming contained values

These methods transform [`Option`](option-enum/option-enum.md) to [`Result`](../result/result-enum/result-enum.md):

* [`ok_or`](option-enum/ok-or-and-ok-or-else.md#ok_or) transforms [`Some(v)`](option-enum/option-enum.md) to [`Ok(v)`](../result/result-enum/result-enum.md), and [`None`](option-enum/option-enum.md) to
  [`Err(err)`](../result/result-enum/result-enum.md) using the provided default `err` value
* [`ok_or_else`](option-enum/ok-or-and-ok-or-else.md#ok_or_else) transforms [`Some(v)`](option-enum/option-enum.md) to [`Ok(v)`](../result/result-enum/result-enum.md), and [`None`](option-enum/option-enum.md) to
  a value of [`Err`](../result/result-enum/result-enum.md) using the provided function
* [`transpose`](option-enum/transpose.md) transposes an [`Option`](option-enum/option-enum.md) of a [`Result`](../result/result-enum/result-enum.md) into a
  [`Result`](../result/result-enum/result-enum.md) of an [`Option`](option-enum/option-enum.md)

These methods transform the [`Some`](option-enum/option-enum.md) variant:

* [`filter`](option-enum/filter.md) calls the provided predicate function on the contained
  value `t` if the [`Option`](option-enum/option-enum.md) is [`Some(t)`](option-enum/option-enum.md), and returns [`Some(t)`](option-enum/option-enum.md)
  if the function returns `true`; otherwise, returns [`None`](option-enum/option-enum.md)
* [`flatten`](option-enum/flatten.md) removes one level of nesting from an [`Option<Option<T>>`](option-enum/option-enum.md)
* [`inspect`](option-enum/inspect.md) method takes ownership of the [`Option`](option-enum/option-enum.md) and applies
  the provided function to the contained value by reference if [`Some`](option-enum/option-enum.md)
* [`map`](option-enum/map.md) transforms [`Option<T>`](option-enum/option-enum.md) to [`Option<U>`](option-enum/option-enum.md) by applying the
  provided function to the contained value of [`Some`](option-enum/option-enum.md) and leaving
  [`None`](option-enum/option-enum.md) values unchanged

These methods transform [`Option<T>`](option-enum/option-enum.md) to a value of a possibly
different type `U`:

* [`map_or`](option-enum/map-or-and-map-or-else.md#map_or) applies the provided function to the contained value of
  [`Some`](option-enum/option-enum.md), or returns the provided default value if the [`Option`](option-enum/option-enum.md) is
  [`None`](option-enum/option-enum.md)
* [`map_or_else`](option-enum/map-or-and-map-or-else.md#map_or_else) applies the provided function to the contained value
  of [`Some`](option-enum/option-enum.md), or returns the result of evaluating the provided
  fallback function if the [`Option`](option-enum/option-enum.md) is [`None`](option-enum/option-enum.md)

These methods combine the [`Some`](option-enum/option-enum.md) variants of two [`Option`](option-enum/option-enum.md) values:

* [`zip`](option-enum/zip-and-zip-with.md#zip) returns [`Some((s, o))`](option-enum/option-enum.md) if `self` is [`Some(s)`](option-enum/option-enum.md) and the
  provided [`Option`](option-enum/option-enum.md) value is [`Some(o)`](option-enum/option-enum.md); otherwise, returns [`None`](option-enum/option-enum.md)
* [`zip_with`](option-enum/zip-and-zip-with.md#zip_with) calls the provided function `f` and returns
  [`Some(f(s, o))`](option-enum/option-enum.md) if `self` is [`Some(s)`](option-enum/option-enum.md) and the provided
  [`Option`](option-enum/option-enum.md) value is [`Some(o)`](option-enum/option-enum.md); otherwise, returns [`None`](option-enum/option-enum.md)

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
