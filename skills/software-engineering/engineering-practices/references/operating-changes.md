# Configuration, delivery and recovery

Match controls to the exposure. A disposable script may need only explicit
inputs and a reproducible build. An operated service with valuable state needs
evidence of what runs, who has access and how to recover. The source examples
below illustrate specific questions. Check the actual platform and version
before relying on its guarantees.

## Who may change this value?

| Meaning and lifetime | Owner |
|---|---|
| A stable invariant | Keep it with the code, type or domain contract. Making it configurable can admit invalid states. |
| A deployment or operating choice | Give it a configuration contract and an explicit source that can vary independently when needed. |
| A credential or other protected value | Establish the authorized consumer, protected source and lifecycle. Configuration may reference the value. Keep real secrets out of tracked examples. |
| A business identity, operation input, migration selection or test case | Use the corresponding record, invocation, migration or fixture. A settings file can become an accidental second database. |

### Example 1 · Where does the order ID belong?

> **One migration** · Pass the selected order IDs to the invocation.
> Keep imported identities in their records and fixed test IDs in fixtures.
>
> **Every deployment** · A routing identifier that varies by environment
> may belong in configuration. Reusing the same type does not imply the
> same owner.

## How does a change take effect?

Choose a file, environment injection, command input or managed provider based
on the capability, project scale and supported ecosystem conventions.
Define required values, defaults, constraints, precedence, rejection behavior
and when changes take effect. A release or restart may suffice. Validate
before dependent work and expose resolved values through a clear interface.
Scattered environment lookups can disagree on defaults.

Keep settings and schema discoverable together. Declare project-specific
inputs in templates. Version the non-sensitive contract, suitable defaults,
placeholders and non-sensitive configuration needed for reproducibility.
Keep private overrides with their approved owner. Make provenance diagnosable
without printing protected values. [Twelve-Factor Config](https://www.12factor.net/config)
discusses deployment settings. [Spring Boot](https://docs.spring.io/spring-boot/reference/features/external-config.html)
illustrates source precedence and validation in one ecosystem.

## What protects the credential?

Distinguish a resource identifier, a workload's identity and credential
material. Prefer supported runtime identity when suitable. Establish
provisioning, least privilege, rotation, revocation and recovery for the
actual consumer. Environment injection alone cannot guarantee confidentiality.
Separate build and runtime access. Check for accidental inclusion in source,
generated files, images, caches, logs, dumps and published artifacts.
Weigh the protection and cost of any new service. See
[OWASP's lifecycle guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
and the examples of [Google credentials](https://docs.cloud.google.com/docs/authentication/application-default-credentials)
and [Docker build secrets](https://docs.docker.com/build/building/secrets/).

## Which artifact is running?

Identify the manifests, locks, schemas, templates and generation steps needed
to reproduce a release. Record which inputs are authored, which are generated
and who maintains them. For a container, identify what the image includes,
what arrives at runtime and which state persists or can be reconstructed.

Verify artifact identity, origin, checks, environment configuration and
permission scope. Keep untrusted changes away from privileged credentials.
Promote the verified artifact where identity matters. If rebuilding, establish
traceability and verify the resulting artifact. Plan schema compatibility,
deployment order and recovery before irreversible changes that might defeat
rollback. Check the active revision, service health and intended effect at
their respective owners. A green pipeline alone establishes none of them.
GitHub illustrates [deployment controls](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments)
and [artifact provenance](https://docs.github.com/en/actions/concepts/security/artifact-attestations).

## What proves recovery?

Establish acceptable loss and downtime, the recovery set, consistency,
retention, protection and compatible application and data versions. Choose a
supported backup or reconstruction mechanism. Include dependent stores,
configuration and access to keys as required, with distinct owners and an
explicit restore order. A persistent volume or image rebuild alone establishes
no backup. Check [volume lifetimes](https://docs.docker.com/engine/storage/volumes/)
or [logical export scope](https://www.postgresql.org/docs/current/app-pgdump.html)
where those mechanisms apply.

Distinguish backup creation, integrity checking, data restoration and recovery
of the application. Before claiming recoverability, demonstrate a representative
isolated restore and check application invariants against the target. Repeat
when material assumptions change. [AWS recovery testing](https://docs.aws.amazon.com/prescriptive-guidance/latest/security-best-practices/test.html)
illustrates the distinction. Keep maintained recovery instructions at their
existing owner and link to contracts without duplicating live values.
