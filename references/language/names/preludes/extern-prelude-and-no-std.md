# Extern prelude, and the `no_std` attribute

r[names.preludes.extern]

r[names.preludes.extern.intro]
External crates imported with [`extern crate`](../../items/extern-crate-and-no-link.md) in the root module or provided to the compiler (as with the `--extern` flag with `rustc`) are added to the *extern prelude*. If imported with an alias such as `extern crate orig_name as new_name`, then the symbol `new_name` is instead added to the prelude.

r[names.preludes.extern.core]
The [`core`](../../../core/core-crate.md) crate is always added to the extern prelude.

r[names.preludes.extern.std]
The [`std`](../../../std/std-crate-and-what-its-documentation-contains.md) crate is added as long as the [`no_std` attribute](#the-no_std-attribute) is not specified in the crate root.

r[names.preludes.extern.edition2018]

> [!EDITION-2018]
> In the 2015 edition, crates in the extern prelude cannot be referenced via [use declarations](../../items/use-declarations/use-declarations.md), so it is generally standard practice to include `extern crate` declarations to bring them into scope.
>
> Beginning in the 2018 edition, [use declarations](../../items/use-declarations/use-declarations.md) can reference crates in the extern prelude, so it is considered unidiomatic to use `extern crate`.

> [!NOTE]
> Additional crates that ship with `rustc`, such as [`alloc`](../../../alloc/alloc-crate.md), and [`test`](../../../compiler-crates/test-harness/test-crate.md), are not automatically included with the `--extern` flag when using Cargo. They must be brought into scope with an `extern crate` declaration, even in the 2018 edition.
>
> ```rust
> extern crate alloc;
> use alloc::rc::Rc;
> ```
>
> Cargo does bring in `proc_macro` to the extern prelude for proc-macro crates only.

## The `no_std` attribute

r[names.preludes.extern.no_std]

r[names.preludes.extern.no_std.intro]
The *`no_std` [attribute](../../attributes/attributes.md)* causes the [`std`](../../../std/std-crate-and-what-its-documentation-contains.md) crate to not be linked automatically and the [standard library prelude](standard-library-prelude.md) to instead use the `core` prelude.

> [!EXAMPLE]
> 
> ```rust,ignore
> #![no_std]
> ```

> [!NOTE]
> Using `no_std` is useful when either the crate is targeting a platform that does not support the standard library or is purposefully not using the capabilities of the standard library. Those capabilities are mainly dynamic memory allocation (e.g. `Box` and `Vec`) and file and network capabilities (e.g. `std::fs` and `std::io`).

> [!WARNING]
> Using `no_std` does not prevent the standard library from being linked. It is still valid to write `extern crate std` in the crate or in one of its dependencies; this will cause the compiler to link the `std` crate into the program.

r[names.preludes.extern.no_std.syntax]
The `no_std` attribute uses the [MetaWord](../../attributes/meta-item-attribute-syntax.md) syntax.

r[names.preludes.extern.no_std.allowed-positions]
The `no_std` attribute may only be applied to the crate root.

r[names.preludes.extern.no_std.duplicates]
The `no_std` attribute may be used any number of times on a form.

> [!NOTE]
> `rustc` lints against any use following the first.

r[names.preludes.extern.no_std.module]
The `no_std` attribute changes the [standard library prelude](standard-library-prelude.md) to use the `core` prelude instead of the `std` prelude.

r[names.preludes.extern.no_std.edition2018]

> [!EDITION-2018]
> Before the 2018 edition, `std` is injected into the crate root by default. If `no_std` is specified, `core` is injected instead. Starting with the 2018 edition, regardless of `no_std` being specified, neither is injected into the crate root.

Source: [`preludes`](https://doc.rust-lang.org/1.100.1/reference/names/preludes.html#extern-prelude).
