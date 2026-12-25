# Features: the `[features]` section

## Features

Cargo "features" provide a mechanism to express [conditional compilation](../../../language/conditional-compilation/configuration-predicates.md) and
[optional dependencies](optional-dependencies.md). A package defines a set of
named features in the `[features]` table of `Cargo.toml`, and each feature can
either be enabled or disabled. Features for the package being built can be
enabled on the command-line with flags such as `--features`. Features for
dependencies can be enabled in the dependency declaration in `Cargo.toml`.

> [!NOTE]
> New crates or versions published on crates.io are now limited to
> a maximum of 300 features. Exceptions are granted on a case-by-case basis.
> See this [blog post](https://blog.rust-lang.org/2023/10/26/broken-badges-and-23k-keywords.html) for details. Participation in solution discussions is
> encouraged via the crates.io Zulip stream.

See also the [Features Examples](examples/smaller-builds-and-extended-behavior.md) chapter for some examples of how features can
be used.

## The `[features]` section

Features are defined in the `[features]` table in `Cargo.toml`. Each feature
specifies an array of other features or optional dependencies that it enables.
The following examples illustrate how features could be used for a 2D image
processing library where support for different image formats can be optionally
included:

```toml
[features]
# Defines a feature named `webp` that does not enable any other features.
webp = []
```

With this feature defined, [`cfg` expressions](../../../language/conditional-compilation/configuration-predicates.md) can be used to conditionally
include code to support the requested feature at compile time. For example,
inside `lib.rs` of the package could include this:

```rust
// This conditionally includes a module which implements WEBP support.
#[cfg(feature = "webp")]
pub mod webp;
```

Cargo sets features in the package using the `rustc` [`--cfg` flag](../../../compiler/command-line-arguments/cfg-and-check-cfg.md), and code
can test for their presence with the [`cfg` attribute](../../../language/conditional-compilation/the-cfg-attribute.md) or the [`cfg` macro](../../../core/macros/cfg-macro.md).

Features can list other features to enable. For example, the ICO image format
can contain BMP and PNG images, so when it is enabled, it should make sure
those other features are enabled, too:

```toml
[features]
bmp = []
png = []
ico = ["bmp", "png"]
webp = []
```

Feature names may include characters from the [Unicode XID standard](https://unicode.org/reports/tr31/) (which
includes most letters), and additionally allows starting with `_` or digits
`0` through `9`, and after the first character may also contain `-`, `+`, or
`.`.

> [!NOTE]
> [crates.io](https://crates.io/) imposes additional constraints on feature name syntax
> that they must only be [ASCII alphanumeric](../../../core/primitive-types/char-type/ascii/is-ascii-alphabetic-and-is-ascii-alphanumeric.md#is_ascii_alphanumeric) characters or `_`, `-`, or `+`.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html).
