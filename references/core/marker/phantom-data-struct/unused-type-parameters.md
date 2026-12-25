# `PhantomData`: unused type parameters

## Unused type parameters

It sometimes happens that you have unused type parameters which
indicate what type of data a struct is "tied" to, even though that
data is not actually found in the struct itself. Here is an
example where this arises with [FFI](../../../book/advanced-features/unsafe-rust/using-extern-functions-to-call-external-code.md#using-extern-functions-to-call-external-code). The foreign interface uses
handles of type `*mut ()` to refer to Rust values of different
types. We track the Rust type using a phantom type parameter on
the struct `ExternalResource` which wraps a handle.

```rust
# #![allow(dead_code)]
# trait ResType { }
# struct ParamType;
# mod foreign_lib {
#     pub fn new(_: usize) -> *mut () { 42 as *mut () }
#     pub fn do_stuff(_: *mut (), _: usize) {}
# }
# fn convert_params(_: ParamType) -> usize { 42 }
use std::marker::PhantomData;

struct ExternalResource<R> {
   resource_handle: *mut (),
   resource_type: PhantomData<R>,
}

impl<R: ResType> ExternalResource<R> {
    fn new() -> Self {
        let size_of_res = size_of::<R>();
        Self {
            resource_handle: foreign_lib::new(size_of_res),
            resource_type: PhantomData,
        }
    }

    fn do_stuff(&self, param: ParamType) {
        let foreign_params = convert_params(param);
        foreign_lib::do_stuff(self.resource_handle, foreign_params);
    }
}
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L811).
