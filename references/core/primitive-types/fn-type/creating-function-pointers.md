# Primitive type `fn`: creating function pointers from function names

## Creating function pointers

When `bar` is the name of a function, then the expression `bar` is *not* a
function pointer. Rather, it denotes a value of an unnameable type that
uniquely identifies the function `bar`. The value is zero-sized because the
type already identifies the function. This has the advantage that "calling"
the value (it implements the `Fn*` traits) does not require dynamic
dispatch.

This zero-sized type *coerces* to a regular function pointer. For example:

```rust
fn bar(x: i32) {}

let not_bar_ptr = bar; // `not_bar_ptr` is zero-sized, uniquely identifying `bar`
assert_eq!(size_of_val(&not_bar_ptr), 0);

let bar_ptr: fn(i32) = not_bar_ptr; // force coercion to function pointer
assert_eq!(size_of_val(&bar_ptr), size_of::<usize>());

let footgun = &bar; // this is a shared reference to the zero-sized type identifying `bar`
```

The last line shows that `&bar` is not a function pointer either. Rather, it
is a reference to the function-specific ZST. `&bar` is basically never what you
want when `bar` is a function.

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1921).
