# `Vec`: `split_off`

```rust
#[must_use = "use `.truncate()` if you don't need the other half"]
pub fn split_off(&mut self, at: usize) -> Self
where
    A: Clone,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.4.0.

Splits the collection into two at the given index.

Returns a newly allocated vector containing the elements in the range
`[at, len)`. After the call, the original vector will be left containing
the elements `[0, at)` with its previous capacity unchanged.

- If you want to take ownership of the entire contents and capacity of
  the vector, see [`mem::take`](../../../../core/mem/take-function.md) or [`mem::replace`](../../../../core/mem/replace-function.md).
- If you don't need the returned vector at all, see [`Vec::truncate`](truncate.md).
- If you want to take ownership of an arbitrary subslice, or you don't
  necessarily want to store the removed items in a vector, see [`Vec::drain`](drain.md).

## Panics

Panics if `at > len`.

## Examples

```rust
let mut vec = vec!['a', 'b', 'c'];
let vec2 = vec.split_off(1);
assert_eq!(vec, ['a']);
assert_eq!(vec2, ['b', 'c']);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3112).
