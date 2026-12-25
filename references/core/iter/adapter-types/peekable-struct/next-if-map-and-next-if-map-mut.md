# `Peekable`: consuming and converting with `next_if_map` and `next_if_map_mut`

## `Peekable::next_if_map`

```rust
pub fn next_if_map<R>(
    &mut self,
    f: impl FnOnce(I::Item) -> Result<R, I::Item>,
) -> Option<R>
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.94.0.

 Consumes the next value of this iterator and applies a function `f` on it,
 returning the result if the closure returns `Ok`.

 Otherwise if the closure returns `Err` the value is put back for the next iteration.

 The content of the `Err` variant is typically the original value of the closure,
 but this is not required. If a different value is returned,
 the next `peek()` or `next()` call will result in this new value.
 This is similar to modifying the output of `peek_mut()`.

 If the closure panics, the next value will always be consumed and dropped
 even if the panic is caught, because the closure never returned an `Err` value to put back.

 See also: [`next_if_map_mut`](#next_if_map_mut).

## `next_if_map_mut`

```rust
pub fn next_if_map_mut<R>(
    &mut self,
    f: impl FnOnce(&mut I::Item) -> Option<R>,
) -> Option<R>
```

`impl<I: Iterator> Peekable<I>`. Stable since 1.94.0.

Gives a mutable reference to the next value of the iterator and applies a function `f` to it,
returning the result and advancing the iterator if `f` returns `Some`.

Otherwise, if `f` returns `None`, the next value is kept for the next iteration.

If `f` panics, the item that is consumed from the iterator as if `Some` was returned from `f`.
The value will be dropped.

This is similar to `next_if_map`, except ownership of the item is not given to `f`.
This can be preferable if `f` would copy the item anyway.

### Examples

Parse the leading decimal number from an iterator of characters.

```rust
let mut iter = "125 GOTO 10".chars().peekable();
let mut line_num = 0_u32;
while let Some(digit) = iter.next_if_map_mut(|c| c.to_digit(10)) {
    line_num = line_num * 10 + digit;
}
assert_eq!(line_num, 125);
assert_eq!(iter.collect::<String>(), " GOTO 10");
```

Source: [`peekable.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/peekable.rs#L410).
