# Primitive type `reference`: which traits `&T` and `&mut T` implement

## Trait implementations

The following traits are implemented for all `&T`, regardless of the type of its referent:

* [`Copy`](../../marker/copy-trait/copy-trait.md)
* [`Clone`](../../clone/clone-trait/clone-trait-and-additional-implementors.md) \(Note that this will not defer to `T`'s `Clone` implementation if it exists!)
* [`Deref`](../../ops/deref-trait/deref-trait-and-example.md#deref)
* [`Borrow`](../../borrow-trait/borrow-trait-and-method.md#borrow)
* [`fmt::Pointer`](../../fmt/pointer-trait.md)

`&mut T` references get all of the above except `Copy` and `Clone` (to prevent creating
multiple simultaneous mutable borrows), plus the following, regardless of the type of its
referent:

* [`DerefMut`](../../ops/deref-trait/deref-mut-trait.md)
* [`BorrowMut`](../../borrow-module.md)

The following traits are implemented on `&T` references if the underlying `T` also implements
that trait:

* All the traits in [`std::fmt`](../../fmt/display-trait.md) except [`fmt::Pointer`](../../fmt/pointer-trait.md) (which is implemented regardless of the type of its referent) and [`fmt::Write`](../../fmt/write-trait/write-trait.md)
* [`PartialOrd`](../../cmp/partial-ord-trait/partial-ord-trait-and-corollaries.md)
* [`Ord`](../../cmp/ord-trait/ord-trait-and-corollaries.md)
* [`PartialEq`](../../cmp/partial-eq-trait/partial-eq-trait.md)
* [`Eq`](../../cmp/eq-trait-and-derive.md)
* [`AsRef`](../../convert/as-ref-trait/as-ref-trait-and-method.md)
* [`Fn`](../../ops/closure-traits/fn-trait.md) \(in addition, `&T` references get [`FnMut`](../../ops/closure-traits/fn-mut-trait.md) and [`FnOnce`](../../ops/closure-traits/fn-once-trait.md) if `T: Fn`)
* [`Hash`](../../hash/hash-trait/hash-trait.md)
* [`ToSocketAddrs`](../../../std/net/to-socket-addrs-trait/to-socket-addrs-trait.md)
* [`Sync`](../../marker/sync-trait.md)

`&mut T` references get all of the above except `ToSocketAddrs`, plus the following, if `T`
implements that trait:

* [`AsMut`](../../convert/as-mut-trait.md)
* [`FnMut`](../../ops/closure-traits/fn-mut-trait.md) \(in addition, `&mut T` references get [`FnOnce`](../../ops/closure-traits/fn-once-trait.md) if `T: FnMut`)
* [`fmt::Write`](../../fmt/write-trait/write-trait.md)
* [`Iterator`](../../iter/iterator-trait/iterator-trait-and-item.md)
* [`DoubleEndedIterator`](../../iter/double-ended-iterator-trait/double-ended-iterator-trait.md)
* [`ExactSizeIterator`](../../iter/exact-size-iterator-trait/exact-size-iterator-trait.md)
* [`FusedIterator`](../../iter/fused-iterator-trait.md)
* [`TrustedLen`](../../iter/trusted-len-trait.md)
* [`Send`](../../marker/send-trait.md)
* [`io::Write`](../../io/write-trait/write-trait.md)
* [`Read`](../../../alloc/io/read-trait/read-trait.md)
* [`Seek`](../../io/seek-trait/seek-trait.md)
* [`BufRead`](../../../alloc/io/buf-read-trait/buf-read-trait.md)

In addition, `&T` references implement [`Send`](../../marker/send-trait.md) if and only if `T` implements [`Sync`](../../marker/sync-trait.md).

Note that due to method call deref coercion, simply calling a trait method will act like they
work on references as well as they do on owned values! The implementations described here are
meant for generic contexts, where the final type `T` is a type parameter or otherwise not
locally known.

## Every implemented trait

### Operator traits

```rust
impl<G: ?Sized + Coroutine<R>, R> Coroutine<R> for Pin<&mut G>
impl<'a, 'b: 'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<&'a mut U> for &'b mut T
impl<'a, 'b: 'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<&'a U> for &'b mut T
impl<'a, 'b: 'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<&'a U> for &'b T
impl<'a, T: PointeeSized + Unsize<U>, U: PointeeSized> DispatchFromDyn<&'a U> for &'a T
impl<'a, T: PointeeSized + Unsize<U>, U: PointeeSized> DispatchFromDyn<&'a mut U> for &'a mut T
```

### Conversion traits

```rust
impl<T: PointeeSized> From<&mut T> for NonNull<T>
impl<T: PointeeSized> From<&T> for NonNull<T>
```

### Comparison, cloning, hashing and marker traits

```rust
impl<A, B: PointeeSized> PartialEq<&B> for &A where A: PartialEq<B> + PointeeSized
impl<A, B: PointeeSized> PartialOrd<&B> for &A where A: PartialOrd<B> + PointeeSized
impl<A, B: PointeeSized> PartialEq<&mut B> for &mut A where A: PartialEq<B> + PointeeSized
impl<A, B: PointeeSized> PartialOrd<&mut B> for &mut A where A: PartialOrd<B> + PointeeSized
impl<A, B: PointeeSized> PartialEq<&mut B> for &A where A: PartialEq<B> + PointeeSized
impl<A, B: PointeeSized> PartialEq<&B> for &mut A where A: PartialEq<B> + PointeeSized
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1646).
