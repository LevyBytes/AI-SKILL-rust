# `str`: deprecated `slice_unchecked` and `slice_mut_unchecked`

## `slice_unchecked`

```rust
#[must_use]
pub unsafe fn slice_unchecked(&self, begin: usize, end: usize) -> &str
```

`impl str`. Stable since 1.0.0. Deprecated since 1.29.0: use `get_unchecked(begin..end)` instead.

Creates a string slice from another string slice, bypassing safety
checks.

This is generally not recommended, use with caution! For a safe
alternative see [`str`](../str-type.md) and [`Index`](../../../ops/index-trait.md#index).

This new slice goes from `begin` to `end`, including `begin` but
excluding `end`.

To get a mutable string slice instead, see the
[`slice_mut_unchecked`](#slice_mut_unchecked) method.

### Safety

Callers of this function are responsible that three preconditions are
satisfied:

* `begin` must not exceed `end`.
* `begin` and `end` must be byte positions within the string slice.
* `begin` and `end` must lie on UTF-8 sequence boundaries.

### Examples

```rust
let s = "Löwe 老虎 Léopard";

unsafe {
    assert_eq!("Löwe 老虎 Léopard", s.slice_unchecked(0, 21));
}

let s = "Hello, world!";

unsafe {
    assert_eq!("world", s.slice_unchecked(7, 12));
}
```

## `slice_mut_unchecked`

```rust
pub unsafe fn slice_mut_unchecked(&mut self, begin: usize, end: usize) -> &mut str
```

`impl str`. Stable since 1.5.0. Deprecated since 1.29.0: use `get_unchecked_mut(begin..end)` instead.

Creates a string slice from another string slice, bypassing safety
checks.

This is generally not recommended, use with caution! For a safe
alternative see [`str`](../str-type.md) and [`IndexMut`](../../../ops/index-mut-trait.md).

This new slice goes from `begin` to `end`, including `begin` but
excluding `end`.

To get an immutable string slice instead, see the
[`slice_unchecked`](#slice_unchecked) method.

### Safety

Callers of this function are responsible that three preconditions are
satisfied:

* `begin` must not exceed `end`.
* `begin` and `end` must be byte positions within the string slice.
* `begin` and `end` must lie on UTF-8 sequence boundaries.

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L785).
