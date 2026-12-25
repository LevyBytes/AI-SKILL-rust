# `Clone`: `clone` and `clone_from`

## `clone`

```rust
#[must_use = "cloning is often expensive and is not expected to have side effects"]
fn clone(&self) -> Self
```

Required. Stable since 1.0.0; const is nightly-only: `const_clone`.

Returns a duplicate of the value.

Note that what "duplicate" means varies by type:

- For most types, this creates a deep, independent copy
- For reference types like `&T`, this creates another reference to the same value
- For smart pointers like [`Arc`](../../../alloc/sync/arc-struct/arc-struct.md) or [`Rc`](../../../alloc/rc/rc-struct/rc-struct.md), this increments the reference count
  but still points to the same underlying data

### Examples

```rust
# #![allow(noop_method_call)]
let hello = "Hello"; // &str implements Clone

assert_eq!("Hello", hello.clone());
```

Example with a reference-counted type:

```rust
use std::sync::{Arc, Mutex};

let data = Arc::new(Mutex::new(vec![1, 2, 3]));
let data_clone = data.clone(); // Creates another Arc pointing to the same Mutex

{
    let mut lock = data.lock().unwrap();
    lock.push(4);
}

// Changes are visible through the clone because they share the same underlying data
assert_eq!(*data_clone.lock().unwrap(), vec![1, 2, 3, 4]);
```

## `clone_from`

```rust
fn clone_from(&mut self, source: &Self)
```

Provided. Stable since 1.0.0; const is nightly-only: `const_clone`.

Performs copy-assignment from `source`.

`a.clone_from(&b)` is equivalent to `a = b.clone()` in functionality,
but can be overridden to reuse the resources of `a` to avoid unnecessary
allocations.

Source: [`clone.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/clone.rs#L236).
