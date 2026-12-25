# The `no_implicit_prelude` attribute

r[names.preludes.no_implicit_prelude]

r[names.preludes.no_implicit_prelude.intro]
The *`no_implicit_prelude` [attribute](../../attributes/attributes.md)* is used to prevent implicit preludes from being brought into scope.

> [!EXAMPLE]
> ```rust
> // The attribute can be applied to the crate root to affect
> // all modules.
> #![no_implicit_prelude]
>
> // Or it can be applied to a module to only affect that module
> // and its descendants.
> #[no_implicit_prelude]
> mod example {
>     // ...
> }
> ```

r[names.preludes.no_implicit_prelude.syntax]
The `no_implicit_prelude` attribute uses the [MetaWord](../../attributes/meta-item-attribute-syntax.md) syntax.

r[names.preludes.no_implicit_prelude.allowed-positions]
The `no_implicit_prelude` attribute may only be applied to the crate or to a module.

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[names.preludes.no_implicit_prelude.duplicates]
The `no_implicit_prelude` attribute may be used any number of times on a form.

> [!NOTE]
> `rustc` lints against any use following the first.

r[names.preludes.no_implicit_prelude.excluded-preludes]
The `no_implicit_prelude` attribute prevents the [standard library prelude](standard-library-prelude.md), [extern prelude](extern-prelude-and-no-std.md), [`macro_use` prelude](language-macro-use-and-tool-preludes.md#macro_use-prelude), and the [tool prelude](language-macro-use-and-tool-preludes.md#tool-prelude) from being brought into scope for the module and its descendants.

r[names.preludes.no_implicit_prelude.implicitly-imported-macros]

> [!NOTE]
> Despite `#![no_implicit_prelude]`, `rustc` currently brings certain macros implicitly into scope. Those macros are:
>
> - [`assert!`](../../../core/macros/assert-macro.md)
> - [`cfg!`](../../../core/macros/cfg-macro.md)
> - [`cfg_select!`](../../../core/macros/cfg-select-macro.md)
> - [`column!`](../../../core/macros/line-and-column.md)
> - [`compile_error!`](../../../core/macros/compile-error-macro.md)
> - [`concat!`](../../../core/macros/concat-and-concat-bytes.md)
> - [`concat_bytes!`](../../../core/macros/concat-and-concat-bytes.md)
> - [`env!`](../../../core/macros/env-and-option-env.md)
> - [`file!`](../../../core/macros/file-macro.md)
> - [`format_args!`](../../../core/macros/format-args-and-const-format-args.md)
> - [`include!`](../../../core/macros/include-macro.md)
> - [`include_bytes!`](../../../core/macros/include-str-and-include-bytes.md)
> - [`include_str!`](../../../core/macros/include-str-and-include-bytes.md)
> - [`line!`](../../../core/macros/line-and-column.md)
> - [`module_path!`](../../../core/macros/module-path-macro.md)
> - [`option_env!`](../../../core/macros/env-and-option-env.md)
> - [`panic!`](../../../std/macros/panic-macro.md)
> - [`stringify!`](../../../core/macros/stringify-macro.md)
> - [`unreachable!`](../../../core/macros/unreachable-macro.md)
>
> E.g., this works:
>
> ```rust
> #![no_implicit_prelude]
> fn main() { assert!(true); }
> ```
>
> Don't rely on this behavior; it may be removed in the future. Always bring the items you need into scope explicitly when using `#![no_implicit_prelude]`.
>
> For details, see [Rust PR #62086](https://github.com/rust-lang/rust/pull/62086) and [Rust PR #139493](https://github.com/rust-lang/rust/pull/139493).

r[names.preludes.no_implicit_prelude.lang]
The `no_implicit_prelude` attribute does not affect the [language prelude](language-macro-use-and-tool-preludes.md#language-prelude).

r[names.preludes.no_implicit_prelude.edition2018]

> [!EDITION-2018]
> In the 2015 edition, the `no_implicit_prelude` attribute does not affect the [`macro_use` prelude](language-macro-use-and-tool-preludes.md#macro_use-prelude), and all macros exported from the standard library are still included in the `macro_use` prelude. Starting in the 2018 edition, the attribute does remove the `macro_use` prelude.

Source: [`preludes`](https://doc.rust-lang.org/1.100.1/reference/names/preludes.html#the-no_implicit_prelude-attribute).
