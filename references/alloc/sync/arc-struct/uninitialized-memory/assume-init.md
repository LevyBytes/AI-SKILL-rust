# `Arc`: finishing a `MaybeUninit` value or slice with `assume_init`

## `assume_init`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub unsafe fn assume_init(self) -> Arc<T, A>
```

`impl<T, A: Allocator> Arc<MaybeUninit<T>, A>`. Stable since 1.82.0.

Converts to `Arc<T>`.

### Safety

As with [`MaybeUninit::assume_init`](../../../../core/mem/maybe-uninit-union/assume-init.md),
it is up to the caller to guarantee that the inner value
really is in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

### Examples

```rust
use std::sync::Arc;

let mut five = Arc::<u32>::new_uninit();

// Deferred initialization:
Arc::get_mut(&mut five).unwrap().write(5);

let five = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `assume_init` for `Arc<[MaybeUninit<T>], A>`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub unsafe fn assume_init(self) -> Arc<[T], A>
```

`impl<T, A: Allocator> Arc<[MaybeUninit<T>], A>`. Stable since 1.82.0.

Converts to `Arc<[T]>`.

### Safety

As with [`MaybeUninit::assume_init`](../../../../core/mem/maybe-uninit-union/assume-init.md),
it is up to the caller to guarantee that the inner value
really is in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

### Examples

```rust
use std::sync::Arc;

let mut values = Arc::<[u32]>::new_uninit_slice(3);

// Deferred initialization:
let data = Arc::get_mut(&mut values).unwrap();
data[0].write(1);
data[1].write(2);
data[2].write(3);

let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1502).
