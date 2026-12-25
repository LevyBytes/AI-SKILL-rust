# `--remap-path-scope` and its `documentation` scope

## `--remap-path-scope`: Scopes to which the source remapping should be done

This flag is the equivalent flag from `rustc` `--remap-path-scope`.

Defines which scopes of paths should be remapped by --remap-path-prefix.

### `documentation` scope

`rustdoc` (and by extension `rustc`) have a special `documentation` remapping scope, it
permits remapping source paths that ends up in the generated documentation.

It can specified with `--remap-path-scope=documentation`.

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#--remap-path-scope-scopes-to-which-the-source-remapping-should-be-done).
