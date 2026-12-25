# Symbol name: the `_R` prefix and its parts

> symbol-name → `_R` *[decimal-number](decimal-and-base-62-numbers.md#common-rules)*<sub>opt</sub> *[path](path-productions.md)* *[instantiating-crate](instantiating-crate.md#instantiating-crate)*<sub>opt</sub> *[vendor-specific-suffix](vendor-specific-suffix.md#vendor-specific-suffix)*<sub>opt</sub>

A mangled symbol starts with the two characters `_R` which is a prefix to identify the symbol as a Rust symbol.
The prefix can optionally be followed by a *[decimal-number](decimal-and-base-62-numbers.md#common-rules)* which specifies the encoding version.
This number is currently not used, and is never present in the current encoding.
Following that is a *[path](path-productions.md)* which encodes the path to an entity.
The path is followed by an optional *[instantiating-crate](instantiating-crate.md#instantiating-crate)* which helps to disambiguate entities which may be instantiated multiple times in separate crates.
The final part is an optional *[vendor-specific-suffix](vendor-specific-suffix.md#vendor-specific-suffix)*.

> **Recommended Demangling**
>
> A *symbol-name* should be displayed as the *[path](path-productions.md)*.
> The *[instantiating-crate](instantiating-crate.md#instantiating-crate)* and the *[vendor-specific-suffix](vendor-specific-suffix.md#vendor-specific-suffix)* usually need not be displayed.

> Example:
> ```rust
> std::path::PathBuf::new();
> ```
>
> The symbol for `PathBuf::new` in crate `mycrate` is:
>
> ```text
> _RNvMsr_NtCs3ssYzQotkvD_3std4pathNtB5_7PathBuf3newCs15kBYyAo9fc_7mycrate
> ├┘└───────────────────────┬──────────────────────┘└──────────┬─────────┘
> │                         │                                  │
> │                         │                                  └── instantiating-crate path "mycrate"
> │                         └───────────────────────────────────── path to std::path::PathBuf::new
> └─────────────────────────────────────────────────────────────── `_R` symbol prefix
> ```
>
> Recommended demangling: `<std::path::PathBuf>::new`

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#symbol-name).
