# `std::ops::Receiver` trait

```rust
pub trait Receiver: PointeeSized
```

`std::ops::Receiver`, also `core::ops::Receiver`. Nightly-only: `arbitrary_self_types`.

Indicates that a struct can be used as a method receiver.
That is, a type can use this type as a type of `self`, like this:

```rust,compile_fail
# // This is currently compile_fail because the compiler-side parts
# // of arbitrary_self_types are not implemented
use std::ops::Receiver;

struct SmartPointer<T>(T);

impl<T> Receiver for SmartPointer<T> {
   type Target = T;
}

struct MyContainedType;

impl MyContainedType {
  fn method(self: SmartPointer<Self>) {
    // ...
  }
}

fn main() {
  let ptr = SmartPointer(MyContainedType);
  ptr.method();
}
```

This trait is blanket implemented for any type which implements
[`Deref`](deref-trait-and-example.md#deref), which includes stdlib pointer types like `Box<T>`,`Rc<T>`, `&T`,
and `Pin<P>`. For that reason, it's relatively rare to need to
implement this directly. You'll typically do this only if you need
to implement a smart pointer type which can't implement [`Deref`](deref-trait-and-example.md#deref); perhaps
because you're interfacing with another programming language and can't
guarantee that references comply with Rust's aliasing rules.

When looking for method candidates, Rust will explore a chain of possible
`Receiver`s, so for example each of the following methods work:

```rust
use std::boxed::Box;
use std::rc::Rc;

// Both `Box` and `Rc` (indirectly) implement Receiver

struct MyContainedType;

fn main() {
  let t = Rc::new(Box::new(MyContainedType));
  t.method_a();
  t.method_b();
  t.method_c();
}

impl MyContainedType {
  fn method_a(&self) {

  }
  fn method_b(self: &Box<Self>) {

  }
  fn method_c(self: &Rc<Box<Self>>) {

  }
}
```

## `Target`

```rust
type Target: ?Sized
```

Required. Nightly-only: `arbitrary_self_types`.

The target type on which the method may be called.

Source: [`deref.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/deref.rs#L371).
