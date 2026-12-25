# `slice`: `fill` and `fill_with`

## `fill`

```rust
pub fn fill(&mut self, value: T)
where
    T: Clone,
```

`impl<T> [T]`. Stable since 1.50.0.

Fills `self` with elements by cloning `value`.

### Examples

```rust
let mut buf = vec![0; 10];
buf.fill(1);
assert_eq!(buf, vec![1; 10]);
```

## `fill_with`

```rust
pub fn fill_with<F>(&mut self, f: F)
where
    F: FnMut() -> T,
```

`impl<T> [T]`. Stable since 1.51.0.

Fills `self` with elements returned by calling a closure repeatedly.

This method uses a closure to create new values. If you'd rather
[`Clone`](../../../clone/clone-trait/clone-trait-and-additional-implementors.md) a given value, use [`fill`](#fill). If you want to use the [`Default`](../../../default-trait/default-trait.md)
trait to generate values, you can pass [`Default::default`](../../../default-trait/implementing-default.md#default) as the
argument.

### Examples

```rust
let mut buf = vec![1; 10];
buf.fill_with(Default::default);
assert_eq!(buf, vec![0; 10]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L4183).
