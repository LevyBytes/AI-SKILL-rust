# Rust 1.9.0 (2016-05-26): Libraries

* [`std::sync::Once` is poisoned if its initialization function
  fails](https://github.com/rust-lang/rust/pull/32325).
* [`cell::Ref` and `cell::RefMut` can contain unsized types](https://github.com/rust-lang/rust/pull/32652).
* [Most types implement `fmt::Debug`](https://github.com/rust-lang/rust/pull/32054).
* [The default buffer size used by `BufReader` and `BufWriter` was
  reduced to 8K, from 64K](https://github.com/rust-lang/rust/pull/32695). This is in line with the buffer size
  used by other languages.
* [`Instant`, `SystemTime` and `Duration` implement `+=` and `-=`.
  `Duration` additionally implements `*=` and `/=`](https://github.com/rust-lang/rust/pull/32448).
* [`Skip` is a `DoubleEndedIterator`](https://github.com/rust-lang/rust/pull/31700).
* [`From<[u8; 4]>` is implemented for `Ipv4Addr`](https://github.com/rust-lang/rust/pull/32050).
* [`Chain` implements `BufRead`](https://github.com/rust-lang/rust/pull/32541).
* [`HashMap`, `HashSet` and iterators are covariant](https://github.com/rust-lang/rust/pull/32635).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
