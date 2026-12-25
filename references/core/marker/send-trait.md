# `std::marker::Send` trait

```rust
pub unsafe auto trait Send
```

`std::marker::Send`, also `core::marker::Send`. Stable since 1.0.0.

Types that can be transferred across thread boundaries.

This trait is automatically implemented when the compiler determines it's
appropriate.

An example of a non-`Send` type is the reference-counting pointer
[`rc::Rc`](../../alloc/rc/rc-struct/rc-struct.md). If two threads attempt to clone [`Rc`](../../alloc/rc/rc-struct/rc-struct.md)s that point to the same
reference-counted value, they might try to update the reference count at the
same time, which is [undefined behavior](../../language/unsafety/behavior-considered-undefined.md) because [`Rc`](../../alloc/rc/rc-struct/rc-struct.md) doesn't use atomic
operations. Its cousin [`sync::Arc`](../../alloc/sync/arc-struct/arc-struct.md) does use atomic operations (incurring
some overhead) and thus is `Send`.

See [the Nomicon](../../unsafe-rust/concurrency/send-and-sync.md) and the [`Sync`](sync-trait.md) trait for more details.

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L92).
