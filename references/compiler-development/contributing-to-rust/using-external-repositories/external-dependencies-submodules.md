# External dependencies (submodules)

Building Rust will also use external git repositories tracked using [git submodules](https://git-scm.com/book/en/v2/Git-Tools-Submodules).
The complete list may be found in the [`.gitmodules`](https://github.com/rust-lang/rust/blob/HEAD/.gitmodules) file.
Some of these projects are required (like `stdarch` for the standard library) and
some of them are optional (like `src/doc/book`).

Usage of submodules is discussed more in the [Using Git chapter](../using-git/what-git-submodules-are.md).

Some of the submodules are allowed to be in a "broken" state where they
either don't build or their tests don't pass, e.g. the documentation books
like [The Rust Reference](https://github.com/rust-lang/reference/).
Maintainers of these projects will be notified
when the project is in a broken state, and they should fix them as soon as possible.
The current status is tracked on the [toolstate website](https://rust-lang-nursery.github.io/rust-toolstate/).
More information may be found on the Forge [Toolstate chapter](https://forge.rust-lang.org/infra/toolstate.html).
In practice, it is very rare for documentation to have broken toolstate.

Breakage is not allowed in the beta and stable channels, and must be addressed
before the PR is merged.
They are also not allowed to be broken on `main` in the week leading up to the beta cut.

Source: [`external-repos`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/external-repos.md#external-dependencies-submodules).
