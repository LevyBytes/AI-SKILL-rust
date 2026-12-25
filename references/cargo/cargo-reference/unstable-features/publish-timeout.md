# `publish.timeout`: how long `cargo publish` waits for the index

* Tracking Issue: [11222](https://github.com/rust-lang/cargo/issues/11222)

The `publish.timeout` key in a config file can be used to control how long
`cargo publish` waits between posting a package to the registry and it being
available in the local index.

A timeout of `0` prevents any checks from occurring. The current default is
`60` seconds.

It requires the `-Zpublish-timeout` command-line options to be set.

```toml
# config.toml
[publish]
timeout = 300  # in seconds
```

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#publish-timeout).
