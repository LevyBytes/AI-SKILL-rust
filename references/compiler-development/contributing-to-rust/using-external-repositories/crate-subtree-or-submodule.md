# Using external repositories: crates.io, subtree or submodule

The `rust-lang/rust` git repository depends on several other repos in the `rust-lang` organization.
There are three main ways we use dependencies:

1. As a Cargo dependency through crates.io (e.g. `rustc-rayon`)
2. As a git (e.g. `clippy`) or a [josh](https://josh-project.github.io/josh/intro.html) (e.g. `miri`) subtree
3. As a git submodule (e.g. `cargo`)

As a general rule:

- Use crates.io for libraries that could be useful for others in the ecosystem
- Use subtrees for tools that depend on compiler internals and need to be updated if there are breaking
  changes
- Use submodules for tools that are independent of the compiler

Source: [`external-repos`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/external-repos.md).
