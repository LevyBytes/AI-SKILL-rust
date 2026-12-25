# `Pin<&T>` and `Pin<&mut T>`: `map_unchecked` and `map_unchecked_mut`

## `map_unchecked`

```rust
pub unsafe fn map_unchecked<U, F>(self, func: F) -> Pin<&'a U>
where
    U: ?Sized,
    F: FnOnce(&T) -> &U,
```

`impl<'a, T: ?Sized> Pin<&'a T>`. Stable since 1.33.0.

Constructs a new pin by mapping the interior value.

For example, if you wanted to get a `Pin` of a field of something,
you could use this to get access to that field in one line of code.
However, there are several gotchas with these "pinning projections";
see the [`pin` module](../../pin/projections-and-structural-pinning.md#projections-and-structural-pinning) documentation for further details on that topic.

### Safety

This function is unsafe. You must guarantee that the data you return
will not move so long as the argument value does not move (for example,
because it is one of the fields of that value), and also that you do
not move out of the argument you receive to the interior function.

## `map_unchecked_mut`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub unsafe fn map_unchecked_mut<U, F>(self, func: F) -> Pin<&'a mut U>
where
    U: ?Sized,
    F: FnOnce(&mut T) -> &mut U,
```

`impl<'a, T: ?Sized> Pin<&'a mut T>`. Stable since 1.33.0.

Constructs a new pin by mapping the interior value.

For example, if you wanted to get a `Pin` of a field of something,
you could use this to get access to that field in one line of code.
However, there are several gotchas with these "pinning projections";
see the [`pin` module](../../pin/projections-and-structural-pinning.md#projections-and-structural-pinning) documentation for further details on that topic.

### Safety

This function is unsafe. You must guarantee that the data you return
will not move so long as the argument value does not move (for example,
because it is one of the fields of that value), and also that you do
not move out of the argument you receive to the interior function.

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1538).
