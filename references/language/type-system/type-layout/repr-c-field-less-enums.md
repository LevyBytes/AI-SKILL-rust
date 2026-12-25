# `#[repr(C)]` Field-less Enums

r[layout.repr.c.enum]

r[layout.repr.c.enum.discriminant]
For a [field-less enum](../../items/enumerations/field-less-enums-and-unit-only-enums.md) with the `C` representation, the discriminant values must either all be representable by the `int` type in the target platform's C ABI or all be representable by its `unsigned int` type.

> [!NOTE]
> `repr(C)` enums without a primitive representation have discriminant values of type `isize`. See [items.enum.discriminant.type](../../items/enumerations/explicit-and-implicit-discriminants.md). The size and alignment are determined from the discriminant values (according to the rule below) *after* they have been cast to `isize`.

> [!NOTE]
> `rustc` accepts enums whose discriminant values do not meet this requirement but lints against them. This will become an error in the future.

r[layout.repr.c.enum.size-align]
A [field-less enum](../../items/enumerations/field-less-enums-and-unit-only-enums.md) with the `C` representation has the same size and alignment as a C enum with the same discriminant values and no fixed underlying type.

```rust
# use core::ffi::c_int;
# use core::mem::{align_of, size_of};
#[repr(C)]
enum E {
    V1,
    V2,
}

#[cfg(target_arch = "x86_64")]
{
    assert_eq!(size_of::<E>(), size_of::<c_int>());
    assert_eq!(align_of::<E>(), align_of::<c_int>());
}
```

> [!NOTE]
> The enum representation in C is implementation defined, so this is really a "best guess". In particular, this may be incorrect when the C code of interest is compiled with certain flags.
>
> For maximum portability, prefer setting the size and alignment explicitly using a [primitive representation](primitive-representations-of-enums.md) on the Rust side and a fixed underlying type (introduced in C23) on the C side.

> [!WARNING]
> There are crucial differences between an `enum` in the C language and Rust's [field-less enums](../../items/enumerations/field-less-enums-and-unit-only-enums.md) with this representation. An `enum` in C is mostly a `typedef` plus some named constants; in other words, an object of an `enum` type can hold any integer value. For example, this is often used for bitflags in `C`. In contrast, Rust’s [field-less enums](../../items/enumerations/field-less-enums-and-unit-only-enums.md) can only legally hold the discriminant values, everything else is [undefined behavior](../../unsafety/behavior-considered-undefined.md). Therefore, using a field-less enum in FFI to model a C `enum` is often wrong.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#reprc-field-less-enums).
