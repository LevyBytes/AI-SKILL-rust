# Application binary interface (ABI) and the `used` attribute

## Application binary interface (ABI)

r[abi]

r[abi.intro]
This section documents features that affect the ABI of the compiled output of a crate.

See *[extern functions](../items/functions/extern-function-qualifier.md)* for information on specifying the ABI for exporting functions. See *[external blocks](../items/external-blocks/external-blocks.md)* for information on specifying the ABI for linking external libraries.

## The `used` attribute

r[abi.used]

r[abi.used.intro]
The *`used` [attribute](../attributes/attributes.md)* forces a [static](../items/static-items/static-items.md) to be kept in the output object file (.o, .rlib, etc., excluding final binaries) even if it's never used or referenced by any other item in the crate. The linker, however, is still free to remove it.

> [!EXAMPLE]
> ```rust
> // lib.rs
>
> // This is kept because of `#[used]`.
> #[used]
> static S1: u8 = 0;
>
> // This is removable because it's unused.
> #[allow(dead_code)]
> static S2: u8 = 0;
>
> // This is kept because it's publicly reachable.
> pub static S3: u8 = 0;
>
> // This is kept because it's referenced by a publicly
> // reachable function.
> static S4: u8 = 0;
> #[unsafe(no_mangle)] pub fn f4() -> &'static u8 { &S4 }
>
> // This is removable because it's referenced only by a
> // private, unused (dead) function.
> static S5: u8 = 0;
> #[allow(dead_code)]
> fn f5() -> &'static u8 { &S5 }
> ```
>
> ```console
> $ rustc -O --emit=obj --crate-type=rlib lib.rs
> $ LC_ALL=C nm -C lib.o
> 0000000000000000 R lib::S1
> 0000000000000000 R lib::S3
> 0000000000000000 r lib::S4
> 0000000000000000 T f4
> ```

r[abi.used.syntax]
The `used` attribute uses the [MetaWord](../attributes/meta-item-attribute-syntax.md) syntax.

r[abi.used.allowed-positions]
The `used` attribute may only be applied to [`static` items](../items/static-items/static-items.md).

r[abi.used.duplicates]
Only the first use of `used` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first.

Source: [`abi`](https://doc.rust-lang.org/1.100.1/reference/abi.html).
