# `Box`: finishing a `MaybeUninit` box with `assume_init` and `write`

## `assume_init`

```rust
pub unsafe fn assume_init(self) -> Box<T, A>
```

`impl<T, A: Allocator> Box<MaybeUninit<T>, A>`. Stable since 1.82.0; const is nightly-only: `const_heap`.

Converts to `Box<T, A>`.

### Safety

[Undefined behavior when the value is not yet initialized](../../../rc/unique-rc-struct/write-and-assume-init.md#safety).

### Examples

```rust
let mut five = Box::<u32>::new_uninit();
// Deferred initialization:
five.write(5);
let five: Box<u32> = unsafe { five.assume_init() };

assert_eq!(*five, 5)
```

## `write`

```rust
pub fn write(boxed: Self, value: T) -> Box<T, A>
```

`impl<T, A: Allocator> Box<MaybeUninit<T>, A>`. Stable since 1.87.0.

Writes the value and converts to `Box<T, A>`.

This method converts the box similarly to [`Box::assume_init`](#assume_init) but
writes `value` into it before conversion thus guaranteeing safety.
In some scenarios use of this method may improve performance because
the compiler may be able to optimize copying from stack.

### Examples

```rust
let big_box = Box::<[usize; 1024]>::new_uninit();

let mut array = [0; 1024];
for (i, place) in array.iter_mut().enumerate() {
    *place = i;
}

// The optimizer may be able to elide this copy, so previous code writes
// to heap directly.
let big_box = Box::write(big_box, array);

for (i, x) in big_box.iter().enumerate() {
    assert_eq!(*x, i);
}
```

## `assume_init` for `Box<[MaybeUninit<T>], A>`

```rust
pub unsafe fn assume_init(self) -> Box<[T], A>
```

`impl<T, A: Allocator> Box<[MaybeUninit<T>], A>`. Stable since 1.82.0.

Converts to `Box<[T], A>`.

### Safety

As with [`MaybeUninit::assume_init`](../../../../core/mem/maybe-uninit-union/assume-init.md),
it is up to the caller to guarantee that the values
really are in an initialized state.
Calling this when the content is not yet fully initialized
causes immediate undefined behavior.

### Examples

```rust
let mut values = Box::<[u32]>::new_uninit_slice(3);
// Deferred initialization:
values[0].write(1);
values[1].write(2);
values[2].write(3);
let values = unsafe { values.assume_init() };

assert_eq!(*values, [1, 2, 3])
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L1242).
