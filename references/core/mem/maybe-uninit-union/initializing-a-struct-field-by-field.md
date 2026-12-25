# `MaybeUninit`: initializing a struct field by field

## Initializing a struct field-by-field

You can use `MaybeUninit<T>` and the [`&raw mut`](../../../language/type-system/types/pointer-types.md) syntax to initialize structs field by field:

```rust
use std::mem::MaybeUninit;

#[derive(Debug, PartialEq)]
pub struct Foo {
    name: String,
    list: Vec<u8>,
}

let foo = {
    let mut uninit: MaybeUninit<Foo> = MaybeUninit::uninit();
    let ptr = uninit.as_mut_ptr();

    // Initializing the `name` field
    // Using `write` instead of assignment via `=` to not call `drop` on the
    // old, uninitialized value.
    unsafe { (&raw mut (*ptr).name).write("Bob".to_string()); }

    // Initializing the `list` field
    // If there is a panic here, then the `String` in the `name` field leaks.
    unsafe { (&raw mut (*ptr).list).write(vec![0, 1, 2]); }

    // All the fields are initialized, so we call `assume_init` to get an initialized Foo.
    unsafe { uninit.assume_init() }
};

assert_eq!(
    foo,
    Foo {
        name: "Bob".to_string(),
        list: vec![0, 1, 2]
    }
);
```

Note that we have not initialized the padding, but that's fine -- it does not have to be
initialized. In fact, even if we had initialized the padding in `uninit`, those bytes would be
lost when copying the result: no matter the contents of the padding bytes in `uninit`, they will
always be uninitialized in `foo`.

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
