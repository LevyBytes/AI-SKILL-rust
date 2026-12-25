# Symbol path: the kinds of path

> path → \
>       *[crate-root](path-crate-root.md)* \
>    | *[inherent-impl](path-inherent-impl.md)* \
>    | *[trait-impl](path-trait-impl.md)* \
>    | *[trait-definition](path-trait-definition.md)* \
>    | *[nested-path](path-nested-path-and-namespace.md)* \
>    | *[generic-args](path-generic-arguments.md)* \
>    | *[backref](backref.md)*

A *path* represents a variant of a [Rust path](../../language/names/paths/simple-paths.md) to some entity.
In addition to typical Rust path segments using identifiers,
it uses extra elements to represent unnameable entities (like an `impl`) or generic arguments for monomorphized items.

The initial tag character can be used to determine which kind of path it represents:

| Tag | Rule | Description |
|-----|------|-------------|
| `C` | *[crate-root](path-crate-root.md)* | The root of a crate path. |
| `M` | *[inherent-impl](path-inherent-impl.md)* | An inherent implementation. |
| `X` | *[trait-impl](path-trait-impl.md)* | A trait implementation. |
| `Y` | *[trait-definition](path-trait-definition.md)* | A trait definition. |
| `N` | *[nested-path](path-nested-path-and-namespace.md)* | A nested path. |
| `I` | *[generic-args](path-generic-arguments.md)* | Generic arguments. |
| `B` | *[backref](backref.md)* | A back reference. |

Source: [`v0`](https://doc.rust-lang.org/1.100.1/rustc/symbol-mangling/v0.html#symbol-path).
