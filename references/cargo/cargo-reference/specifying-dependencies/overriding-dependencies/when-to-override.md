# Overriding dependencies: situations and which mechanism fits

The desire to override a dependency can arise through a number of scenarios.
Most of them, however, boil down to the ability to work with a crate before
it's been published to [crates.io](https://crates.io/). For example:

* A crate you're working on is also used in a much larger application you're
  working on, and you'd like to test a bug fix to the library inside of the
  larger application.
* An upstream crate you don't work on has a new feature or a bug fix on the
  master branch of its git repository which you'd like to test out.
* You're about to publish a new major version of your crate, but you'd like to
  do integration testing across an entire package to ensure the new major
  version works.
* You've submitted a fix to an upstream crate for a bug you found, but you'd
  like to immediately have your application start depending on the fixed
  version of the crate to avoid blocking on the bug fix getting merged.

These scenarios can be solved with the [`[patch]` manifest
section](patch-section.md#the-patch-section).

This chapter walks through a few different use cases, and includes details
on the different ways to override a dependency.

* Example use cases
    * [Testing a bugfix](testing-a-bugfix.md)
    * [Working with an unpublished minor version](unpublished-minor-version.md#working-with-an-unpublished-minor-version)
        * [Overriding repository URL](unpublished-minor-version.md#overriding-repository-url)
    * [Prepublishing a breaking change](prepublishing-a-breaking-change.md)
    * [Using `[patch]` with multiple versions](patch-section.md#using-patch-with-multiple-versions)
* Reference
    * [The `[patch]` section](patch-section.md#the-patch-section)
    * [The `[replace]` section](replace-section.md)
    * [`paths` overrides](paths-overrides.md)

> [!NOTE]
> See also specifying a dependency with [multiple locations](../version-key-with-git-or-path.md#multiple-locations), which
> can be used to override the source for a single dependency declaration in a
> local package.

## Dependency resolution: overrides

Cargo has several mechanisms to override dependencies within the graph. The
Overriding Dependencies chapter goes into detail on how to use overrides.
The overrides appear as an overlay to a registry, replacing the patched
version with the new entry. Otherwise, resolution is performed like normal.

Source: [`overriding-dependencies`](https://doc.rust-lang.org/1.100.1/cargo/reference/overriding-dependencies.html), [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html).
