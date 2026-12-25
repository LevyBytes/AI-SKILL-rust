# `Vec`: comparing vectors with `PartialOrd` and `Ord`

## `PartialOrd<Vec<T, A2>>` for `Vec<T, A1>`

```rust
impl<T, A1, A2> PartialOrd<Vec<T, A2>> for Vec<T, A1> where T: PartialOrd, A1: Allocator, A2: Allocator
```

Stable since 1.0.0.

Implements comparison of vectors, [lexicographically](../../../core/cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

## `Ord` for `Vec<T, A>`

```rust
impl<T: Ord, A: Allocator> Ord for Vec<T, A>
```

Stable since 1.0.0.

Implements ordering of vectors, [lexicographically](../../../core/cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L4291).
