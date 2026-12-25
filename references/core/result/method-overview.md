# `Result` method overview: querying, references, extracting and transforming

## Method overview

In addition to working with pattern matching, [`Result`](result-enum/result-enum.md) provides a
wide variety of different methods.

## Querying the variant

The [`is_ok`](result-enum/is-ok-and-is-err.md#is_ok) and [`is_err`](result-enum/is-ok-and-is-err.md#is_err) methods return [`true`](../primitive-types/bool-type/bool-type.md) if the [`Result`](result-enum/result-enum.md)
is [`Ok`](result-enum/result-enum.md) or [`Err`](result-enum/result-enum.md), respectively.

The [`is_ok_and`](result-enum/predicate-tests-is-ok-and-is-err-and.md#is_ok_and) and [`is_err_and`](result-enum/predicate-tests-is-ok-and-is-err-and.md#is_err_and) methods apply the provided function
to the contents of the [`Result`](result-enum/result-enum.md) to produce a boolean value. If the [`Result`](result-enum/result-enum.md) does not have the expected variant
then [`false`](../primitive-types/bool-type/bool-type.md) is returned instead without executing the function.

## Adapters for working with references

* [`as_ref`](result-enum/as-ref-and-as-mut.md#as_ref) converts from `&Result<T, E>` to `Result<&T, &E>`
* [`as_mut`](result-enum/as-ref-and-as-mut.md#as_mut) converts from `&mut Result<T, E>` to `Result<&mut T, &mut E>`
* [`as_deref`](result-enum/as-deref-and-as-deref-mut.md#as_deref) converts from `&Result<T, E>` to `Result<&T::Target, &E>`
* [`as_deref_mut`](result-enum/as-deref-and-as-deref-mut.md#as_deref_mut) converts from `&mut Result<T, E>` to
  `Result<&mut T::Target, &mut E>`

## Extracting contained values

These methods extract the contained value in a [`Result<T, E>`](result-enum/result-enum.md) when it
is the [`Ok`](result-enum/result-enum.md) variant. If the [`Result`](result-enum/result-enum.md) is [`Err`](result-enum/result-enum.md):

* [`expect`](result-enum/expect.md) panics with a provided custom message
* [`unwrap`](result-enum/unwrap.md) panics with a generic message
* [`unwrap_or`](result-enum/unwrap-with-a-default.md#unwrap_or) returns the provided default value
* [`unwrap_or_default`](result-enum/unwrap-with-a-default.md#unwrap_or_default) returns the default value of the type `T`
  (which must implement the [`Default`](../default-trait/default-trait.md) trait)
* [`unwrap_or_else`](result-enum/unwrap-with-a-default.md#unwrap_or_else) returns the result of evaluating the provided
  function
* [`unwrap_unchecked`](result-enum/unwrap-unchecked-and-unwrap-err-unchecked.md#unwrap_unchecked) produces *[undefined behavior](../../language/unsafety/behavior-considered-undefined.md)*

The panicking methods [`expect`](result-enum/expect.md) and [`unwrap`](result-enum/unwrap.md) require `E` to
implement the [`Debug`](../fmt/debug-trait/debug-trait.md) trait.

These methods extract the contained value in a [`Result<T, E>`](result-enum/result-enum.md) when it
is the [`Err`](result-enum/result-enum.md) variant. They require `T` to implement the [`Debug`](../fmt/debug-trait/debug-trait.md)
trait. If the [`Result`](result-enum/result-enum.md) is [`Ok`](result-enum/result-enum.md):

* [`expect_err`](result-enum/expect-err-and-unwrap-err.md#expect_err) panics with a provided custom message
* [`unwrap_err`](result-enum/expect-err-and-unwrap-err.md#unwrap_err) panics with a generic message
* [`unwrap_err_unchecked`](result-enum/unwrap-unchecked-and-unwrap-err-unchecked.md#unwrap_err_unchecked) produces *[undefined behavior](../../language/unsafety/behavior-considered-undefined.md)*

## Transforming contained values

These methods transform [`Result`](result-enum/result-enum.md) to [`Option`](../option/option-enum/option-enum.md):

* [`err`](result-enum/ok-and-err.md#err) transforms [`Result<T, E>`](result-enum/result-enum.md) into [`Option<E>`](../option/option-enum/option-enum.md),
  mapping [`Err(e)`](result-enum/result-enum.md) to [`Some(e)`](../option/option-enum/option-enum.md) and [`Ok(v)`](result-enum/result-enum.md) to [`None`](../option/option-enum/option-enum.md)
* [`ok`](result-enum/ok-and-err.md#ok) transforms [`Result<T, E>`](result-enum/result-enum.md) into [`Option<T>`](../option/option-enum/option-enum.md),
  mapping [`Ok(v)`](result-enum/result-enum.md) to [`Some(v)`](../option/option-enum/option-enum.md) and [`Err(e)`](result-enum/result-enum.md) to [`None`](../option/option-enum/option-enum.md)
* [`transpose`](result-enum/transpose.md) transposes a [`Result`](result-enum/result-enum.md) of an [`Option`](../option/option-enum/option-enum.md) into an
  [`Option`](../option/option-enum/option-enum.md) of a [`Result`](result-enum/result-enum.md)

These methods transform the contained value of the [`Ok`](result-enum/result-enum.md) variant:

* [`map`](result-enum/map.md) transforms [`Result<T, E>`](result-enum/result-enum.md) into [`Result<U, E>`](result-enum/result-enum.md) by applying
  the provided function to the contained value of [`Ok`](result-enum/result-enum.md) and leaving
  [`Err`](result-enum/result-enum.md) values unchanged
* [`inspect`](result-enum/inspect-and-inspect-err.md#inspect) takes ownership of the [`Result`](result-enum/result-enum.md), applies the
  provided function to the contained value by reference,
  and then returns the [`Result`](result-enum/result-enum.md)

These methods transform the contained value of the [`Err`](result-enum/result-enum.md) variant:

* [`map_err`](result-enum/map-err.md) transforms [`Result<T, E>`](result-enum/result-enum.md) into [`Result<T, F>`](result-enum/result-enum.md) by
  applying the provided function to the contained value of [`Err`](result-enum/result-enum.md) and
  leaving [`Ok`](result-enum/result-enum.md) values unchanged
* [`inspect_err`](result-enum/inspect-and-inspect-err.md#inspect_err) takes ownership of the [`Result`](result-enum/result-enum.md), applies the
  provided function to the contained value of [`Err`](result-enum/result-enum.md) by reference,
  and then returns the [`Result`](result-enum/result-enum.md)

These methods transform a [`Result<T, E>`](result-enum/result-enum.md) into a value of a possibly
different type `U`:

* [`map_or`](result-enum/map-or-map-or-else-and-map-or-default.md#map_or) applies the provided function to the contained value of
  [`Ok`](result-enum/result-enum.md), or returns the provided default value if the [`Result`](result-enum/result-enum.md) is
  [`Err`](result-enum/result-enum.md)
* [`map_or_else`](result-enum/map-or-map-or-else-and-map-or-default.md#map_or_else) applies the provided function to the contained value
  of [`Ok`](result-enum/result-enum.md), or applies the provided default fallback function to the
  contained value of [`Err`](result-enum/result-enum.md)

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
