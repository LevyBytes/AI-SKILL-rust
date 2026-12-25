# `std::fmt::Pointer` trait

```rust
pub trait Pointer: PointeeSized
```

`std::fmt::Pointer`, also `core::fmt::Pointer`. Stable since 1.0.0.

`p` formatting.

The `Pointer` trait should format its output as a memory location. This is commonly presented
as hexadecimal. For more information on formatters, see [the module-level documentation](../../alloc/fmt/module-and-basic-usage.md).

Printing of pointers is not a reliable way to discover how Rust programs are implemented.
The act of reading an address changes the program itself, and may change how the data is represented
in memory, and may affect which optimizations are applied to the code.

The printed pointer values are not guaranteed to be stable nor unique identifiers of objects.
Rust allows moving values to different memory locations, and may reuse the same memory locations
for different purposes.

There is no guarantee that the printed value can be converted back to a pointer.

## Examples

Basic usage with `&i32`:

```rust
let x = &42;

let address = format!("{x:p}"); // this produces something like '0x7f06092ac6d0'
```

Implementing `Pointer` on a type:

```rust
use std::fmt;

struct Length(i32);

impl fmt::Pointer for Length {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        // use `as` to convert to a `*const T`, which implements Pointer, which we can use

        let ptr = self as *const Self;
        fmt::Pointer::fmt(&ptr, f)
    }
}

let l = Length(42);

println!("l is in memory here: {l:p}");

let l_ptr = format!("{l:018p}");
assert_eq!(l_ptr.len(), 18);
assert_eq!(&l_ptr[..2], "0x");
```

## `fmt`

```rust
fn fmt(&self, f: &mut Formatter<'_>) -> Result
```

Required. Stable since 1.0.0.

Formats the value using the given formatter.

### Errors

[When to return `Err`: only when the `Formatter` returns it](display-fmt.md#errors).

Source: [`fmt`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/fmt/mod.rs#L1491).
