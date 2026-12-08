# Execution threat model and controls

Learner code, source text, stdin, generated files and harness responses are
attacker-controlled. Assume learners try network exfiltration, filesystem
access, fork bombs, endless loops, memory/output exhaustion, compiler exploits
and sandbox escapes. The FastAPI service, image build pipeline, Docker daemon,
host kernel, authenticated identity provider and private storage are trusted.

## Enforced per execution

The provider requires a Linux engine with memory, CPU quota and PID controllers
and Docker's built-in seccomp profile. Unsupported engines fail closed. It never
pulls an image for a request. The create options explicitly enforce:

| Boundary | Setting |
| --- | --- |
| Identity | UID/GID 10001, no root user |
| Network | network mode none, network disabled, no ports |
| CPU | one CPU quota |
| Memory | 768 MiB default; swap ceiling equals RAM ceiling |
| Processes | PID limit 64, init process for child reaping |
| Root filesystem | read-only |
| Workspace | 128 MiB tmpfs, explicit exec, nodev/nosuid, private UID and mode 0700 |
| Temporary files | 16 MiB tmpfs, noexec/nodev/nosuid |
| Privilege | all capabilities dropped, no-new-privileges, not privileged |
| System calls | engine built-in seccomp; optional configured gVisor runtime |
| Descriptors/core | 128 open files; core dumps disabled |
| Files | harness hard file-size limit 8 MiB plus external tmpfs ceiling |
| Mounts | no bind mounts, host directories, volumes or Docker socket |
| Namespaces | private PID/IPC/network, no host namespace modes |
| Secrets | only explicit nonsecret execution environment variables |
| Deadline | harness total compile/run deadline 1–30 seconds; external +5s allowance |
| Output | 64 KiB combined text; 6 MB bounded wire response; 8 MB rotating log |
| Graphs | at most four PNGs, 1 MiB each; bounded pixel count and PNG verification |
| Cleanup | force remove in finally; expiry labels and periodic orphan reaper |
| Admission | bounded semaphore, immediate capacity rejection |

Workspace execution is needed for C++ binaries; `/workspace` deliberately cannot
be `noexec`. Milestone 2 live tests found Docker supplies that default unless
`exec` is explicitly requested; the provider now requests it and tests the actual
mount flags. `/tmp` remains `noexec`. Rootfs compiler/interpreter binaries remain executable. Network
disabled prevents package downloads; bundled packages are installed only during
trusted builds. There is no eval, exec or local subprocess fallback in the API.

The harness shares a UID with learner processes. A learner can kill or interfere
with it and can forge output and PNGs. The API validates the bounded result and
checks ownership when persisting it. Harness self-reported time/exit code is not
trusted accounting or grading evidence. The outer deadline and Docker limits
do not depend on the harness remaining cooperative.

## Limits and operations

Docker containers share a host kernel. These controls reduce exposure; they do
not prove resistance to kernel, runtime, compiler or interpreter vulnerabilities.
Use a maintained dedicated sandbox host, rootless Docker or user namespace
remapping, and gVisor/Kata/microVM isolation for hostile public multi-tenant use.
Test the selected runtime with the supplied opt-in suite before enabling users.
The engine currently must advertise the built-in seccomp profile; arbitrary
daemon custom profiles are rejected until explicitly reviewed.

The API's Docker credentials are highly privileged. Do not expose the daemon
unauthenticated or place its socket in learner containers. For production use a
dedicated remote sandbox daemon over mutually authenticated TLS; run the API and
database elsewhere. A compromise of the trusted API/orchestrator could otherwise
control the daemon. The local Compose database is a development convenience.
No application volume or secret is passed into a sandbox.

The reaper in the API repairs missed cleanup while it runs; deploy the independent
reaper as a supervised process so jobs are removed during API outages. If both
are down, the OS limits remain, but an orphan can survive until a reaper returns.
SDK calls have bounded network timeouts; daemon unavailability may delay cleanup.
Docker SDK calls can also raise raw Requests transport errors. Milestone 2
handles those alongside Docker exceptions so a busy/unreachable engine reports
unavailable, releases admission slots, and does not kill either reaper loop.
Monitor `sandbox_cleanup_failed`, daemon health and expired container counts.

The semaphore is per process, with no distributed queue, tenant quotas or fleet
admission controller. Place TLS, request deadlines, rate limits and per-user
quotas at an authenticated gateway before public exposure. Bound slow uploads
there as well: the application byte cap does not implement an upload time limit.
Add storage quotas, malware scanning, retention and orphan reconciliation before
large untrusted uploads. Uploaded notebooks/models are attachments and must
never be auto-executed or unpickled in a trusted process.

JWT verification uses a configured static public key, not automatic JWKS rotation.
Rotate with rolling deployments coordinated with the identity provider. No admin
or cross-owner data API exists. PostgreSQL credentials/volumes and private blob
backups need separate operational access controls and encryption.

Unit tests assert actual Docker SDK arguments, failure handling and cleanup.
Opt-in integration tests inspect effective HostConfig and inside-container UID,
seccomp, capabilities, no-new-privileges, blocked network, read-only filesystem,
timeouts and output limits. A unit pass is not a live isolation attestation.

References: [Docker Engine security](https://docs.docker.com/engine/security/),
[built-in seccomp](https://docs.docker.com/engine/security/seccomp/),
[rootless Docker](https://docs.docker.com/engine/security/rootless/).
