# `Option`: which method modifies an option in place

## Modifying an [`Option`](option-enum/option-enum.md) in-place

These methods return a mutable reference to the contained value of an
[`Option<T>`](option-enum/option-enum.md):

* [`insert`](option-enum/insert.md) inserts a value, dropping any old contents
* [`get_or_insert`](option-enum/get-or-insert.md#get_or_insert) gets the current value, inserting a provided
  default value if it is [`None`](option-enum/option-enum.md)
* [`get_or_insert_default`](option-enum/get-or-insert.md#get_or_insert_default) gets the current value, inserting the
  default value of type `T` (which must implement [`Default`](../default-trait/default-trait.md)) if it is
  [`None`](option-enum/option-enum.md)
* [`get_or_insert_with`](option-enum/get-or-insert.md#get_or_insert_with) gets the current value, inserting a default
  computed by the provided function if it is [`None`](option-enum/option-enum.md)

These methods transfer ownership of the contained value of an
[`Option`](option-enum/option-enum.md):

* [`take`](option-enum/take-and-take-if.md#take) takes ownership of the contained value of an [`Option`](option-enum/option-enum.md), if
  any, replacing the [`Option`](option-enum/option-enum.md) with [`None`](option-enum/option-enum.md)
* [`replace`](option-enum/replace.md) takes ownership of the contained value of an [`Option`](option-enum/option-enum.md),
  if any, replacing the [`Option`](option-enum/option-enum.md) with a [`Some`](option-enum/option-enum.md) containing the
  provided value

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs).
