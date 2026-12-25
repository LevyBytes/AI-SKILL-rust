# `Vec`: setting the length with `resize` and `resize_with`

## `resize`

```rust
pub fn resize(&mut self, new_len: usize, value: T)
```

`impl<T: Clone, A: Allocator> Vec<T, A>`. Stable since 1.5.0.

Resizes the `Vec` in-place so that `len` is equal to `new_len`.

If `new_len` is greater than `len`, the `Vec` is extended by the
difference, with each additional slot filled with `value`.
If `new_len` is less than `len`, the `Vec` is simply truncated.

This method requires `T` to implement [`Clone`](../../../../core/clone/clone-trait/clone-trait-and-additional-implementors.md),
in order to be able to clone the passed value.
If you need more flexibility (or want to rely on [`Default`](../../../../core/default-module.md) instead of
[`Clone`](../../../../core/clone/clone-trait/clone-trait-and-additional-implementors.md)), use [`Vec::resize_with`](#resize_with).
If you only need to resize to a smaller size, use [`Vec::truncate`](../removing-elements/truncate.md).

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec!["hello"];
vec.resize(3, "world");
assert_eq!(vec, ["hello", "world", "world"]);

let mut vec = vec!['a', 'b', 'c', 'd'];
vec.resize(2, '_');
assert_eq!(vec, ['a', 'b']);
```

## `resize_with`

```rust
pub fn resize_with<F>(&mut self, new_len: usize, f: F)
where
    F: FnMut() -> T,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.33.0.

Resizes the `Vec` in-place so that `len` is equal to `new_len`.

If `new_len` is greater than `len`, the `Vec` is extended by the
difference, with each additional slot filled with the result of
calling the closure `f`. The return values from `f` will end up
in the `Vec` in the order they have been generated.

If `new_len` is less than `len`, the `Vec` is simply truncated.

This method uses a closure to create new values on every push. If
you'd rather [`Clone`](../../../../core/clone/clone-trait/clone-trait-and-additional-implementors.md) a given value, use [`Vec::resize`](#resize). If you
want to use the [`Default`](../../../../core/default-module.md) trait to generate values, you can
pass [`Default::default`](../../../../core/default-trait/implementing-default.md) as the second argument.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1, 2, 3];
vec.resize_with(5, Default::default);
assert_eq!(vec, [1, 2, 3, 0, 0]);

let mut vec = vec![];
let mut p = 1;
vec.resize_with(4, || { p *= 2; p });
assert_eq!(vec, [2, 4, 8, 16]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3528).
