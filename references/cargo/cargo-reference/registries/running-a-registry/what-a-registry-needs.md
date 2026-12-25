# Running a registry: the minimal setup and third-party servers

A minimal registry can be implemented by having a git repository that contains
an index, and a server that contains the compressed `.crate` files created by
[`cargo package`](../../../cargo-commands/publishing-commands/cargo-package/cargo-package-description.md). Users won't be able to use Cargo to publish to it, but this
may be sufficient for closed environments. The index format is described in
[Registry Index](index-config-and-download-endpoint.md).

A full-featured registry that supports publishing will additionally need to
have a web API service that conforms to the API used by Cargo. The web API is
described in [Registry Web API](web-api-and-login.md).

Commercial and community projects are available for building and running a
registry. See <https://github.com/rust-lang/cargo/wiki/Third-party-registries>
for a list of what is available.

Source: [`running-a-registry`](https://doc.rust-lang.org/1.100.1/cargo/reference/running-a-registry.html).
