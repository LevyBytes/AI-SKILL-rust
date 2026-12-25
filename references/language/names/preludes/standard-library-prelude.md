# Preludes: the standard library prelude

## Preludes

r[names.preludes]

r[names.preludes.intro]
A *prelude* is a collection of names that are automatically brought into scope of every module in a crate.

These prelude names are not part of the module itself: they are implicitly queried during [name resolution](../name-resolution/stages-of-name-resolution.md). For example, even though something like [`Box`](../../../alloc/boxed/box-struct/box-struct.md) is in scope in every module, you cannot refer to it as `self::Box` because it is not a member of the current module.

r[names.preludes.kinds]
There are several different preludes:

- Standard library prelude
- [Extern prelude](extern-prelude-and-no-std.md)
- [Language prelude](language-macro-use-and-tool-preludes.md#language-prelude)
- [`macro_use` prelude](language-macro-use-and-tool-preludes.md#macro_use-prelude)
- [Tool prelude](language-macro-use-and-tool-preludes.md#tool-prelude)

## Standard library prelude

r[names.preludes.std]

r[names.preludes.std.intro]
Each crate has a standard library prelude, which consists of the names from a single standard library module.

r[names.preludes.std.module]
The module used depends on the crate's edition, and on whether the [`no_std` attribute](extern-prelude-and-no-std.md#the-no_std-attribute) is applied to the crate:

Edition | `no_std` not applied        | `no_std` applied
--------| --------------------------- | ----------------------------
2015    | [`std::prelude::rust_2015`](../../../std/edition-preludes.md) | [`core::prelude::rust_2015`](../../../core/prelude/core-prelude-and-editions.md)
2018    | [`std::prelude::rust_2018`](../../../std/edition-preludes.md) | [`core::prelude::rust_2018`](../../../core/prelude/core-prelude-and-editions.md)
2021    | [`std::prelude::rust_2021`](../../../std/edition-preludes.md) | [`core::prelude::rust_2021`](../../../core/prelude/core-prelude-and-editions.md)
2024    | [`std::prelude::rust_2024`](../../../std/edition-preludes.md) | [`core::prelude::rust_2024`](../../../core/prelude/core-prelude-and-editions.md)

> [!NOTE]
> [`std::prelude::rust_2015`](../../../std/edition-preludes.md) and [`std::prelude::rust_2018`](../../../std/edition-preludes.md) have the same contents as [`std::prelude::v1`](../../../std/edition-preludes.md).
>
> [`core::prelude::rust_2015`](../../../core/prelude/core-prelude-and-editions.md) and [`core::prelude::rust_2018`](../../../core/prelude/core-prelude-and-editions.md) have the same contents as [`core::prelude::v1`](../../../core/prelude/core-prelude-and-editions.md).

> [!NOTE]
> When one of [`core::panic!`](../../../core/macros/panic-macro-and-examples.md) or [`std::panic!`](../../../std/macros/panic-macro.md) is brought into scope due to the standard library prelude, and a user-written [glob import](../../items/use-declarations/glob-imports.md) brings the other into scope, `rustc` currently allows use of `panic!`, even though it is ambiguous. The user-written glob import takes precedence to resolve this ambiguity.
>
> For details, see [names.resolution.expansion.imports.ambiguity.panic-hack](../name-resolution/ambiguity-between-glob-imports-and-outer-names.md).

Source: [`preludes`](https://doc.rust-lang.org/1.100.1/reference/names/preludes.html).
