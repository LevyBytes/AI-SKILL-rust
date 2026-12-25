# `--write-doc-meta-dir` and `--read-doc-meta-dir`

These options control how rustdoc handles files that combine data from multiple crates.

By default, rustdoc will read the doc meta from the doc output dir itself and merge them together.
This is very easy to use in scripts that manually invoke rustdoc, but it's also slow, because it
performs O(crates) work on every crate, meaning it performs O(crates<sup>2</sup>) work. When
`--write-doc-meta-dir` and/or `--read-doc-meta-dir` are supplied, this is turned off.

When `--write-doc-meta-dir` is supplied, rustdoc will write the crate's shared metadata to
that directory. This is an *intermediate mode* where it may write some files to the doc output
directory, but some features won't work until it is finalized.

When `--read-doc-meta-dir` is supplied, rustdoc runs in *finalize mode*. No crate source code is
passed to rustdoc when it runs in this mode. Multiple `--read-doc-meta-dir` can be passed to
rustdoc, so your build system can split the state between multiple directories if that helps.

`--write-doc-meta-dir` and `--read-doc-meta-dir` cannot both be passed to the same rustdoc invocation.

```console
$ rustdoc crate1.rs --out-dir=doc
$ cat doc/search.index/crateNames/*
rd_("fcrate1")
$ rustdoc crate2.rs --out-dir=doc
$ cat doc/search.index/crateNames/*
rd_("fcrate1fcrate2")
```

To delay shared-data merging until the end of a build, so that you only have to perform O(crates)
work, use `--write-doc-meta-dir` on every crate, and the last will use `--read-doc-meta-dir`.

You can use separate metadata directories:

```console
$ rustdoc +nightly crate1.rs --write-doc-meta-dir=crate1.d -Zunstable-options
$ cat doc/search.index/crateNames/*
cat: 'doc/search.index/crateNames/*': No such file or directory
$ rustdoc +nightly crate2.rs --write-doc-meta-dir=crate2.d -Zunstable-options
$ cat doc/search.index/crateNames/*
cat: 'doc/search.index/crateNames/*': No such file or directory
$ rustdoc +nightly --read-doc-meta-dir=crate1.d --read-doc-meta-dir=crate2.d -Zunstable-options
$ cat doc/search.index/crateNames/*
rd_("fcrate1fcrate2")
```

Or you can use a single metadata directory for all of the crates:

```console
$ rustdoc +nightly crate1.rs --write-doc-meta-dir=meta.d -Zunstable-options
$ cat doc/search.index/crateNames/*
cat: 'doc/search.index/crateNames/*': No such file or directory
$ rustdoc +nightly crate2.rs --write-doc-meta-dir=meta.d -Zunstable-options
$ cat doc/search.index/crateNames/*
cat: 'doc/search.index/crateNames/*': No such file or directory
$ rustdoc +nightly --read-doc-meta-dir=meta.d -Zunstable-options
$ cat doc/search.index/crateNames/*
rd_("fcrate1fcrate2")
```

Source: [`unstable-features`](https://doc.rust-lang.org/1.100.1/rustdoc/unstable-features.html#--write-doc-meta-dir-and---read-doc-meta-dir).
