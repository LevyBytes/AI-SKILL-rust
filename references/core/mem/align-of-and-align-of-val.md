# `std::mem`: `align_of` and `align_of_val`

## `align_of`

```rust
#[must_use]
pub const fn align_of<T>() -> usize
```

`std::mem::align_of`, also `core::mem::align_of`. Stable since 1.0.0; const since 1.24.0.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of a type, in bytes.

Every reference to a value of the type `T` must be a multiple of this number.

This is the alignment used for struct fields. It may be smaller than the preferred alignment.

### Examples

```rust
assert_eq!(4, align_of::<i32>());
```

(Caution: [it is not guaranteed](../../language/type-system/type-layout/primitive-data-layout.md) that the alignment of `i32` is `4`;
that is, the above assertion does not pass on all platforms.)

## `align_of_val`

```rust
#[must_use]
pub const fn align_of_val<T: ?Sized>(val: &T) -> usize
```

`std::mem::align_of_val`, also `core::mem::align_of_val`. Stable since 1.0.0; const since 1.85.0.

Returns the [ABI](https://en.wikipedia.org/wiki/Application_binary_interface)-required minimum alignment of the type of the value that `val` points to, in
bytes.

This function is identical to [`align_of::<T>()`](#align_of) whenever [`T: Sized`](../marker/sized-meta-sized-and-pointee-sized-traits.md),
but also supports determining the alignment required by a `dyn Trait` value, which is the
alignment of the underlying concrete type.

### Examples

```rust
assert_eq!(4, align_of_val(&5i32));
```

(Caution: [it is not guaranteed](../../language/type-system/type-layout/primitive-data-layout.md) that the alignment of `i32` is `4`;
that is, this example assertion does not pass on all platforms.)

`dyn` types may have different alignments for different values;
`align_of_val` can be used to learn those alignments:

```rust
let a: &dyn ToString = &1234u16;
let b: &dyn ToString = &String::from("abcd");

assert_eq!(align_of_val(a), align_of::<u16>());
assert_eq!(align_of_val(b), align_of::<String>());
```

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L543).
