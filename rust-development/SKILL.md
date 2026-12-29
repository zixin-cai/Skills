---
name: rust-development
description: Implement, debug, refactor, and review Rust crates, libraries, and command-line tools with attention to ownership, API compatibility, error handling, and targeted tests.
---

# Rust development

Identify the affected crate, its callers, and the observable contract before changing ownership or types. Read the nearest manifest and any inherited workspace settings. Check the edition, minimum supported Rust version, feature gates, target platform, and existing test conventions. Preserve the project's toolchain and dependency policy.

## Decide where the fix belongs

- Reproduce the smallest failing case through the public entry point. For a compiler error, inspect the first conflicting move, borrow, trait bound, or lifetime and the later use that requires it.
- Borrow data for the duration of a call when the caller retains ownership. Move it when the recipient must keep it. If a copy is intentional, identify the independent lifetime or mutation that requires it.
- Keep expected absence distinct from invalid input. Use the crate's existing error type and preserve the original cause when adding context. Review callers before changing public signatures or matching on a new error variant.
- For shared state, trace which task owns each resource through completion, cancellation, and failure. Release a lock before awaiting unrelated work and recheck any assumptions that may have changed while it was released.
- Prefer safe operations. Where existing unsafe code is involved, state the bounds, alignment, aliasing, and lifetime assumptions that apply at each boundary. Check every caller against those assumptions.

## Worked example — read a length-prefixed frame

A streaming decoder receives a two-byte big-endian payload length followed by up to 4,096 bytes. An incomplete frame should leave the input intact. A larger declared length must fail as soon as the header arrives. A complete frame should borrow its payload and return the remaining bytes.

```rust
#[derive(Debug, PartialEq)]
struct Oversize(usize);

type Frame<'a> = (&'a [u8], &'a [u8]);

fn read_frame(input: &[u8]) -> Result<Option<Frame<'_>>, Oversize> {
    if input.len() < 2 {
        return Ok(None);
    }
    let len = u16::from_be_bytes([input[0], input[1]]) as usize;
    if len > 4096 {
        return Err(Oversize(len));
    }
    let body = &input[2..];
    if body.len() < len {
        return Ok(None);
    }
    Ok(Some(body.split_at(len)))
}
```

The caller advances its buffer only on success. The borrowed slices must expire before the caller mutates the backing buffer. If the stream ends with a partial frame, the caller can report truncation because it knows that no further bytes will arrive.

| Input bytes in hexadecimal | Expected outcome |
| --- | --- |
| Empty, `00`, or `00 02 AA` | Need more input, no bytes consumed |
| `00 00 FF` | Empty payload with `FF` left over |
| `00 01 AB 00 00` | Payload `AB`, then a second complete empty frame |
| `10 00` followed by 4,096 bytes | Accept the exact limit |
| `10 01` | Reject length 4,097 immediately |

For each complete frame, test every shorter prefix and assert that it requests more input. Apply that property to the first frame alone when the buffer contains multiple frames.

## Verify the change

Use the project's available checks within the authorized scope. Start with a focused test for the failing case and an adjacent success case. Check dependent callers, documentation examples, and the specific feature combinations the project supports. Some features are mutually exclusive. Avoid broad feature changes to make a test pass.

Review the diff for accidental lockfile changes, hidden allocations, panics on external input, and altered exit codes. Report the commands actually run, the configuration they covered, and any platform or feature left untested.
