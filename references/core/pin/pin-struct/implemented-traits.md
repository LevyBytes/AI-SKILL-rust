# Traits implemented by `Pin`, with its `DerefMut` rule

## `DerefMut` for `Pin<Ptr>`

```rust
impl<Ptr> DerefMut for Pin<Ptr> where Ptr: DerefMut, <Ptr as Deref>::Target: Unpin
```

Stable since 1.33.0; const is nightly-only: `const_convert`.

The `Target` type is restricted to `Unpin` types as it's not safe to obtain a mutable reference
to a pinned value.

For soundness reasons, implementations of `DerefMut` for `Pin<T>` are rejected even when `T` is
a local type not covered by this impl block. (Since `Pin` is [fundamental](../../../language/items/implementations/trait-implementations-and-the-orphan-rule.md), such implementations
would normally be possible.)

## Every implemented trait

### Operator traits

```rust
impl<G: ?Sized + Coroutine<R>, R> Coroutine<R> for Pin<&mut G>
impl<Ptr: Deref> Deref for Pin<Ptr>
impl<Ptr> DerefMut for Pin<Ptr> where Ptr: DerefMut, <Ptr as Deref>::Target: Unpin
impl<Ptr: DerefPure> DerefPure for Pin<Ptr>
impl<Ptr, U> CoerceUnsized<Pin<U>> for Pin<Ptr> where Ptr: CoerceUnsized<U> + PinSafePointer, U: PinSafePointer
impl<Ptr, U> DispatchFromDyn<Pin<U>> for Pin<Ptr> where Ptr: DispatchFromDyn<U> + PinSafePointer, U: PinSafePointer
```

### Comparison, cloning, hashing and marker traits

```rust
impl<Ptr: Copy> Copy for Pin<Ptr>
impl<Ptr: Clone> Clone for Pin<Ptr>
impl<Ptr: Deref, Q: Deref> PartialEq<Pin<Q>> for Pin<Ptr> where Ptr::Target: PartialEq<Q::Target>
impl<Ptr: Deref<Target: Eq>> Eq for Pin<Ptr>
impl<Ptr: Deref, Q: Deref> PartialOrd<Pin<Q>> for Pin<Ptr> where Ptr::Target: PartialOrd<Q::Target>
impl<Ptr: Deref<Target: Ord>> Ord for Pin<Ptr>
impl<Ptr: Deref<Target: Hash>> Hash for Pin<Ptr>
```

### Formatting and error traits

```rust
impl<Ptr: Debug> Debug for Pin<Ptr>
impl<Ptr: Display> Display for Pin<Ptr>
impl<Ptr: Pointer> Pointer for Pin<Ptr>
```

### Other traits

```rust
impl<P> AsyncIterator for Pin<P> where P: DerefMut, P::Target: AsyncIterator
impl<P: PinSafePointer> PinSafePointer for Pin<P>
impl<P> Future for Pin<P> where P: DerefMut<Target: Future>
impl<P> Allocator for Pin<P> where P: Deref<Target: Allocator> + PinSafePointer
```

Source: [`pin.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/pin.rs#L1772).
