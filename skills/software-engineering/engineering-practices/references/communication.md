# Communication and protocol choices

## What must the caller learn before proceeding?

| Need | Candidate | Failure that changes the design |
|---|---|---|
| One owner, same process and lifetime | A typed call behind the module interface | A blocking operation holds scarce resources. |
| An immediate remote answer | An HTTP resource or RPC with a deadline | The caller times out after the server commits. |
| Durable completion later | A command with durable acceptance and a status lookup | A worker disappears after the side effect but before acknowledgment. |
| Several parties react to a fact | An event with a stable identity and schema | A replay reaches a consumer running an older version. |
| A sequence of updates | A stream with explicit flow control and resumption | A slow consumer falls behind and reconnects with a stale cursor. |

Choose a protocol after the interaction. Check supported clients, transport
and proxy constraints, payload sizes, version negotiation, schema evolution,
authentication, error representation, cancellation and observability.
A protocol choice alone cannot guarantee exactly one business effect.

## What can a retry repeat?

### Example 1 · The shipping label exists, but the reply is missing

> The carrier may already have charged for a label. A retry with a fresh
> operation ID can buy a second label. Treat the outcome as unknown until
> the provider or an authoritative record resolves it.

| Observation | Action to evaluate |
|---|---|
| Same operation, same payload | Reuse a supported identity within its documented retention window. Verify the number of labels and charges. |
| Same identity, changed destination | Detect conflicting intent. Obtain a new decision before treating it as a new shipment. |
| No deduplication or status lookup | Preserve uncertainty. Define reconciliation before allowing another side effect. |

For asynchronous work, trace ownership from durable acceptance to commitment
and acknowledgment. Bound queue growth, backoff and retry volume. Check ordering,
cancellation, duplicates and recovery where they change the guarantee. A
reproducible report with retained inputs may simply restart.

## Sources by decision

- **HTTP semantics** · Check [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)
  for method idempotency and [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html)
  for problem details. Verify the provider's actual operation contract separately.
- **RPC** · Compare [gRPC deadlines](https://grpc.io/docs/guides/deadlines/)
  with the client runtime and the server's cancellation behavior.
- **Retries** · [Malcolm Featonby's AWS account](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
  discusses delayed requests and changed intent. Use the actual provider's
  documentation and a bounded test before relying on equivalent behavior.
