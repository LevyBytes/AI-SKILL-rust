# `CoercePointee`: calling trait methods through the pointer

## Dyn compatibility

This macro allows you to dispatch on the user-defined pointer type. That is, traits using the
type as a receiver are dyn-compatible. For example, this compiles:

```rust
#![feature(arbitrary_self_types, derive_coerce_pointee)]
use std::marker::CoercePointee;
use std::ops::Deref;

#[derive(CoercePointee)]
#[repr(transparent)]
struct MySmartPointer<T: ?Sized>(Box<T>);

impl<T: ?Sized> Deref for MySmartPointer<T> {
    type Target = T;
    fn deref(&self) -> &T {
        &self.0
    }
}

// You can always define this trait. (as long as you have #![feature(arbitrary_self_types)])
trait MyTrait {
    fn func(self: MySmartPointer<Self>);
}

// But using `dyn MyTrait` requires #[derive(CoercePointee)].
fn call_func(value: MySmartPointer<dyn MyTrait>) {
    value.func();
}
```

If you remove the `#[derive(CoercePointee)]` annotation from the struct, then the above example
will fail with this error message:

```text
error[E0038]: the trait `MyTrait` is not dyn compatible
  --> src/lib.rs:21:36
   |
17 |     fn func(self: MySmartPointer<Self>);
   |                   -------------------- help: consider changing method `func`'s `self` parameter to be `&self`: `&Self`
...
21 | fn call_func(value: MySmartPointer<dyn MyTrait>) {
   |                                    ^^^^^^^^^^^ `MyTrait` is not dyn compatible
   |
note: for a trait to be dyn compatible it needs to allow building a vtable
      for more information, visit <https://doc.rust-lang.org/reference/items/traits.html#object-safety>
  --> src/lib.rs:17:19
   |
16 | trait MyTrait {
   |       ------- this trait is not dyn compatible...
17 |     fn func(self: MySmartPointer<Self>);
   |                   ^^^^^^^^^^^^^^^^^^^^ ...because method `func`'s `self` parameter cannot be dispatched on
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L1332).
