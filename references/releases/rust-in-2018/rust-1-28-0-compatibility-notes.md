# Rust 1.28.0 (2018-08-02): Compatibility Notes

- [Rust will consider trait objects with duplicated constraints to be the same
  type as without the duplicated constraint.](https://github.com/rust-lang/rust/pull/51276/) For example the below code will
  now fail to compile.
  ```rust
  trait Trait {}

  impl Trait + Send {
      fn test(&self) { println!("one"); } //~ ERROR duplicate definitions with name `test`
  }

  impl Trait + Send + Send {
      fn test(&self) { println!("two"); }
  }
  ```

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
