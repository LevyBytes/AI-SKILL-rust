# Source replacement: mirroring and vendoring

This document is about redirecting communication with [registries](../../registries/using-an-alternate-registry.md)
or repositories of [git-based dependencies](../git-dependencies.md) to another data source, such as a
server mirroring the original registry or an exact local copy.

If you want to patch individual dependencies, see [overriding dependencies](../overriding-dependencies/when-to-override.md) section of this
documentation. If you want to control how Cargo makes network requests, see [`[http]`](../../configuration/network-and-registries/http-proxy-and-tls.md)
and [`[net]`](../../configuration/network-and-registries/net.md) configuration.

A *source* is a provider that contains crates that may be included as
dependencies for a package. Cargo supports the ability to **replace one source
with another** to express strategies such as:

* Vendoring --- custom sources can be defined which represent crates on the local
  filesystem. These sources are subsets of the source that they're replacing and
  can be checked into packages if necessary.

* Mirroring --- sources can be replaced with an equivalent version which acts as a
  cache for crates.io itself.

Cargo has a core assumption about source replacement that the source code is
exactly the same from both sources. Note that this also means that
a replacement source is not allowed to have crates which are not present in the
original source.

As a consequence, source replacement is not appropriate for situations such as
patching a dependency or a private registry. Cargo supports patching
dependencies through the usage of [the `[patch]` key](../overriding-dependencies/when-to-override.md), and private registry support is described in [the Registries
chapter](../../registries/using-an-alternate-registry.md).

When using source replacement, running commands that need to
contact the registry directly[^1] requires passing the `--registry` option. This helps avoid
any ambiguity about which registry to contact, and will use the authentication
token for the specified registry.

[^1]: Examples of such commands are in [Publishing Commands](../../../cargo-commands/publishing-commands/INDEX.md).

Source: [`source-replacement`](https://doc.rust-lang.org/1.100.1/cargo/reference/source-replacement.html).
