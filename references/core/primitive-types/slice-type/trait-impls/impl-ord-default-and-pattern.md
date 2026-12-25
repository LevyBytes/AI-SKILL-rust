# `slice`: `Ord`, `PartialOrd`, `Default` and `Pattern` for `&[char]`

## `Ord` for `[T]`

```rust
impl<T: Ord> Ord for [T]
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements comparison of slices [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

## `PartialOrd` for `[T]`

```rust
impl<T: PartialOrd> PartialOrd for [T]
```

Stable since 1.0.0; const is nightly-only: `const_cmp`.

Implements comparison of slices [lexicographically](../../../cmp/ord-trait/lexicographical-comparison.md#lexicographical-comparison).

## `Default` for `&[T]`

```rust
impl<T> Default for &[T] {
    fn default() -> Self;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty slice.

## `Default` for `&mut [T]`

```rust
impl<T> Default for &mut [T] {
    fn default() -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_default`.

Creates a mutable empty slice.

## `Pattern` for `&'b [char]`

```rust
impl<'b> Pattern for &'b [char]
```

Nightly-only: `pattern`.

Searches for chars that are equal to any of the [`char`](../../char-type/char-type.md)s in the slice.

### Examples

```rust
assert_eq!("Hello world".find(&['o', 'l'][..]), Some(2));
assert_eq!("Hello world".find(&['h', 'w'][..]), Some(6));
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/cmp.rs#L38), [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs), [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs).
