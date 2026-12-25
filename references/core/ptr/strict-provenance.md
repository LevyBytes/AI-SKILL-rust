# `std::ptr`: Strict Provenance

## Strict Provenance

"Strict Provenance" refers to a set of APIs designed to make working with provenance more
explicit. They are intended as substitutes for casting a pointer to an integer and back.

Entirely avoiding integer-to-pointer casts successfully side-steps the inherent ambiguity of
that operation. This benefits compiler optimizations, and it is pretty much a requirement for
using tools like [Miri](https://github.com/rust-lang/miri) and architectures like [CHERI](https://www.cl.cam.ac.uk/research/security/ctsrd/cheri/) that aim to detect and diagnose pointer
misuse.

The key insight to making programming without integer-to-pointer casts *at all* viable is the
[`with_addr`](../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) method:

```text
/// Creates a new pointer with the given address and the provenance  of `self`.
///
/// This is similar to a `addr as *const T` cast,
/// but copies the provenance of `self` to the new pointer.
/// This avoids the inherent ambiguity of the unary cast.
///
/// This is equivalent to using `wrapping_offset` to offset `self` to the given address,
/// and therefore has all the same capabilities and restrictions.
pub fn with_addr(self, addr: usize) -> Self;
```

So you're still able to drop down to the address representation and do whatever
clever bit tricks you want *as long as* you're able to keep around a pointer
into the allocation you care about that can "reconstitute" the provenance.
Usually this is very easy, because you only are taking a pointer, messing with the address,
and then immediately converting back to a pointer. To make this use case more ergonomic,
we provide the [`map_addr`](../primitive-types/pointer-type/address-and-alignment/with-addr-and-map-addr.md) method.

To help make it clear that code is "following" Strict Provenance semantics, we also provide an
[`addr`](../primitive-types/pointer-type/address-and-alignment/addr.md) method which promises that the returned address is not part of a
pointer-integer-pointer roundtrip. In the future we may provide a lint for pointer<->integer
casts to help you audit if your code conforms to strict provenance.

### Using Strict Provenance

Most code needs no changes to conform to strict provenance, as the only really concerning
operation is casts from `usize` to a pointer. For code which *does* cast a `usize` to a pointer,
the scope of the change depends on exactly what you're doing.

In general, you just need to make sure that if you want to convert a `usize` address to a
pointer and then use that pointer to read/write memory, you need to keep around a pointer
that has sufficient provenance to perform that read/write itself. In this way all of your
casts from an address to a pointer are essentially just applying offsets/indexing.

This is generally trivial to do for simple cases like tagged pointers *as long as you
represent the tagged pointer as an actual pointer and not a `usize`*. For instance:

```rust
// A flag we want to pack into our pointer
static HAS_DATA: usize = 0x1;
static FLAG_MASK: usize = !HAS_DATA;

// Our value, which must have enough alignment to have spare least-significant-bits.
let my_precious_data: u32 = 17;
assert!(align_of::<u32>() > 1);

// Create a tagged pointer
let ptr = &my_precious_data as *const u32;
let tagged = ptr.map_addr(|addr| addr | HAS_DATA);

// Check the flag:
if tagged.addr() & HAS_DATA != 0 {
    // Untag and read the pointer
    let data = unsafe { *tagged.map_addr(|addr| addr & FLAG_MASK) };
    assert_eq!(data, 17);
} else {
    unreachable!()
}
```

(Yes, if you've been using [`AtomicUsize`](../sync/atomic/atomic-isize-and-atomic-usize.md) for pointers in concurrent datastructures, you should
be using [`AtomicPtr`](../sync/atomic/atomic-ptr-alias.md) instead. If that messes up the way you atomically manipulate pointers,
we would like to know why, and what needs to be done to fix it.)

Situations where a valid pointer *must* be created from just an address, such as baremetal code
accessing a memory-mapped interface at a fixed address, cannot currently be handled with strict
provenance APIs and should use [exposed provenance](exposed-provenance.md#exposed-provenance).

Source: [`ptr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/mod.rs).
