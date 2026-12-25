# `array`: `map`

```rust
#[must_use]
pub fn map<F, U>(self, f: F) -> [U; N]
where
    F: FnMut(T) -> U,
```

`impl<T, const N: usize> [T; N]`. Stable since 1.55.0; const is nightly-only: `const_array`.

Returns an array of the same size as `self`, with function `f` applied to each element
in order.

If you don't necessarily need a new fixed-size array, consider using
[`Iterator::map`](../../iter/iterator-trait/adapting/map.md) instead.

## Note on performance and stack usage

Note that this method is *eager*.  It evaluates `f` all `N` times before
returning the new array.

That means that `arr.map(f).map(g)` is, in general, *not* equivalent to
`array.map(|x| g(f(x)))`, as the former calls `f` 4 times then `g` 4 times,
whereas the latter interleaves the calls (`fgfgfgfg`).

A consequence of this is that it can have fairly-high stack usage, especially
in debug mode or for long arrays.  The backend may be able to optimize it
away, but especially for complicated mappings it might not be able to.

If you're doing a one-step `map` and really want an array as the result,
then absolutely use this method.  Its implementation uses a bunch of tricks
to help the optimizer handle it well.  Particularly for simple arrays,
like `[u8; 3]` or `[f32; 4]`, there's nothing to be concerned about.

However, if you don't actually need an *array* of the results specifically,
just to process them, then you likely want [`Iterator::map`](../../iter/iterator-trait/adapting/map.md) instead.

For example, rather than doing an array-to-array map of all the elements
in the array up-front and only iterating after that completes,

```rust
# let my_array = [1, 2, 3];
# let f = |x: i32| x + 1;
for x in my_array.map(f) {
    // ...
}
```

It's often better to use an iterator along the lines of

```rust
# let my_array = [1, 2, 3];
# let f = |x: i32| x + 1;
for x in my_array.into_iter().map(f) {
    // ...
}
```

as that's more likely to avoid large temporaries.

## Examples

```rust
let x = [1, 2, 3];
let y = x.map(|v| v + 1);
assert_eq!(y, [2, 3, 4]);

let x = [1, 2, 3];
let mut temp = 0;
let y = x.map(|v| { temp += 1; v * temp });
assert_eq!(y, [1, 4, 9]);

let x = ["Ferris", "Bueller's", "Day", "Off"];
let y = x.map(|v| v.len());
assert_eq!(y, [6, 9, 3, 3]);
```

Source: [`array`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/mod.rs#L609).
