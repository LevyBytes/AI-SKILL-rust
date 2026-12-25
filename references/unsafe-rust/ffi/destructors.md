# Foreign Function Interface: Destructors

Foreign libraries often hand off ownership of resources to the calling code.
When this occurs, we must use Rust's destructors to provide safety and guarantee
the release of these resources (especially in the case of a panic).

For more information about destructors, see the [Drop trait](../../core/ops/drop-trait/drop-trait.md).

Source: [`ffi`](https://doc.rust-lang.org/1.100.1/nomicon/ffi.html#destructors).
