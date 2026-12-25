# `links`: one copy of a native library per binary

The [`links` field](../../the-manifest-format/build-and-links.md#the-links-field) is used to ensure only one copy of a native library is
linked into a binary. The resolver will attempt to find a graph where there is
only one instance of each `links` name. If it is unable to find a graph that
satisfies that constraint, it will return an error.

For example, it is an error if one package depends on [`libgit2-sys`](https://crates.io/crates/libgit2-sys) version
`0.11` and another depends on `0.12`, because Cargo is unable to unify those,
but they both link to the `git2` native library. Due to this requirement, it
is encouraged to be very careful when making SemVer-incompatible releases with
the `links` field if your library is in common use.

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#links).
