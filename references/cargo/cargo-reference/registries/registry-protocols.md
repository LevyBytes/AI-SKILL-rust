# Registry protocols: `git` and `sparse`

Cargo supports two remote registry protocols: `git` and `sparse`. If the registry
index URL starts with `sparse+`, Cargo uses the sparse protocol. Otherwise
Cargo uses the `git` protocol.

The `git` protocol stores index metadata in a git repository and requires Cargo to clone
the entire repo.

The `sparse` protocol fetches individual metadata files using plain HTTP requests.
Since Cargo only downloads the metadata for relevant crates, the `sparse` protocol can
save significant time and bandwidth.

The [crates.io](https://crates.io/) registry supports both protocols. The protocol for crates.io is
controlled via the [`registries.crates-io.protocol`](../configuration/network-and-registries/registries-table.md#registriescrates-ioprotocol) config key.

Source: [`registries`](https://doc.rust-lang.org/1.100.1/cargo/reference/registries.html#registry-protocols).
