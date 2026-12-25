# Why wasn't a newer version selected?

Say you noticed that the latest version of a dependency wasn't selected when you ran:

```console
$ cargo update
```

You can enable some extra logging to see why this happened:

```console
$ env CARGO_LOG=cargo::resolver=trace cargo update
```

> [!NOTE]
> Cargo log targets and levels may change over time.

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#why-wasnt-a-newer-version-selected).
