# `RangeInclusive`: `start`, `end` and `into_inner`

## `start`

```rust
pub const fn start(&self) -> &Idx
```

`impl<Idx> RangeInclusive<Idx>`. Stable since 1.27.0; const since 1.32.0.

Returns the lower bound of the range (inclusive).

When using an inclusive range for iteration, the values of `start()` and
[`end()`](#end) are unspecified after the iteration ended. To determine
whether the inclusive range is empty, use the [`is_empty()`](is-empty.md) method
instead of comparing `start() > end()`.

Note: the value returned by this method is unspecified after the range
has been iterated to exhaustion.

### Examples

```rust
assert_eq!((3..=5).start(), &3);
```

## `end`

```rust
pub const fn end(&self) -> &Idx
```

`impl<Idx> RangeInclusive<Idx>`. Stable since 1.27.0; const since 1.32.0.

Returns the upper bound of the range (inclusive).

When using an inclusive range for iteration, the values of [`start()`](#start)
and `end()` are unspecified after the iteration ended. To determine
whether the inclusive range is empty, use the [`is_empty()`](is-empty.md) method
instead of comparing `start() > end()`.

Note: the value returned by this method is unspecified after the range
has been iterated to exhaustion.

### Examples

```rust
assert_eq!((3..=5).end(), &5);
```

## `into_inner`

```rust
pub fn into_inner(self) -> (Idx, Idx)
```

`impl<Idx> RangeInclusive<Idx>`. Stable since 1.27.0; const is nightly-only: `const_range_bounds`.

Destructures the `RangeInclusive` into (lower bound, upper (inclusive) bound).

Note: the value returned by this method is unspecified after the range
has been iterated to exhaustion.

### Examples

```rust
assert_eq!((3..=5).into_inner(), (3, 5));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L425).
