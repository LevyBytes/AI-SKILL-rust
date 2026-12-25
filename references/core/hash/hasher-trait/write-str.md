# `Hasher`: `write_str`

```rust
fn write_str(&mut self, s: &str)
```

Provided. Nightly-only: `hasher_prefixfree_extras`.

Writes a single `str` into this hasher.

If you're implementing [`Hash`](../hash-trait/hash-trait.md), you generally do not need to call this,
as the `impl Hash for str` does, so you should prefer that instead.

This includes the domain separator for prefix-freedom, so you should
**not** call `Self::write_length_prefix` before calling this.

## Note to Implementers

There are at least two reasonable default ways to implement this.
Which one will be the default is not yet decided, so for now
you probably want to override it specifically.

### The general answer

It's always correct to implement this with a length prefix:

```rust
# #![feature(hasher_prefixfree_extras)]
# struct Foo;
# impl std::hash::Hasher for Foo {
# fn finish(&self) -> u64 { unimplemented!() }
# fn write(&mut self, _bytes: &[u8]) { unimplemented!() }
fn write_str(&mut self, s: &str) {
    self.write_length_prefix(s.len());
    self.write(s.as_bytes());
}
# }
```

And, if your `Hasher` works in `usize` chunks, this is likely a very
efficient way to do it, as anything more complicated may well end up
slower than just running the round with the length.

### If your `Hasher` works byte-wise

One nice thing about `str` being UTF-8 is that the `b'\xFF'` byte
never happens.  That means that you can append that to the byte stream
being hashed and maintain prefix-freedom:

```rust
# #![feature(hasher_prefixfree_extras)]
# struct Foo;
# impl std::hash::Hasher for Foo {
# fn finish(&self) -> u64 { unimplemented!() }
# fn write(&mut self, _bytes: &[u8]) { unimplemented!() }
fn write_str(&mut self, s: &str) {
    self.write(s.as_bytes());
    self.write_u8(0xff);
}
# }
```

This does require that your implementation not add extra padding, and
thus generally requires that you maintain a buffer, running a round
only once that buffer is full (or `finish` is called).

That's because if `write` pads data out to a fixed chunk size, it's
likely that it does it in such a way that `"a"` and `"a\x00"` would
end up hashing the same sequence of things, introducing conflicts.

Source: [`hash`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/hash/mod.rs#L550).
