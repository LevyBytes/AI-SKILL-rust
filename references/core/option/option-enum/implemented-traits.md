# Traits implemented by `Option`, with `Default`

## `Default` for `Option<T>`

```rust
impl<T> Default for Option<T> {
    fn default() -> Option<T>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Returns [`None`](option-enum.md).

### Examples

```rust
let opt: Option<u32> = Option::default();
assert!(opt.is_none());
```

## Traits implemented by `Option`

### Operator traits

```rust
impl<T> Try for Option<T>
impl<T> FromResidual<Option<!>> for Option<T>
impl<T> FromResidual<Yeet<()>> for Option<T>
impl<T> Residual<T> for Option<!>
```

### Conversion traits

```rust
impl<T> From<T> for Option<T>
impl<'a, T> From<&'a Option<T>> for Option<&'a T>
impl<'a, T> From<&'a mut Option<T>> for Option<&'a mut T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<T: Eq> Eq for Option<T>
impl<T: Copy> Copy for Option<T>
impl<T: Hash> Hash for Option<T>
impl<T> Clone for Option<T> where T: Clone
impl<T> UseCloned for Option<T> where T: UseCloned
impl<T> Default for Option<T>
impl<T> StructuralPartialEq for Option<T>
impl<T: PartialEq> PartialEq for Option<T>
impl<T: PartialOrd> PartialOrd for Option<T>
impl<T: Ord> Ord for Option<T>
```

### Formatting and error traits

```rust
impl<T: Debug> Debug for Option<T>
```

### Iterator traits

```rust
impl<T, U> Sum<Option<U>> for Option<T> where T: Sum<U>
impl<T, U> Product<Option<U>> for Option<T> where T: Product<U>
impl<T> IntoIterator for Option<T>
impl<'a, T> IntoIterator for &'a Option<T>
impl<'a, T> IntoIterator for &'a mut Option<T>
impl<T, V: FromIterator<T>> FromIterator<Option<T>> for Option<V>
```

### Other traits

```rust
impl<T: CloneFromCell> CloneFromCell for Option<T>
```

Source: [`option.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/option.rs#L2304).
