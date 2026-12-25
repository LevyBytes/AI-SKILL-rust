# `-Z hint-msrv`: lints that respect `rust-version`

* Tracking Issue: [rust-lang/rust#157574](https://github.com/rust-lang/rust/issues/157574)

The -`Z hint-msrv` CLI flag enables Cargo to pass `package.rust-version` to rustc which can affect which lints are emitted.

You can set this via your global `~/.cargo/config.toml`, and nightly Cargo will
automatically use it, while stable Cargo will silently ignore the unstable
option:

```toml
[unstable]
hint-msrv = true
```

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#hint-msrv).
