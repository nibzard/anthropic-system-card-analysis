# 3 Product-Specific Risk Mitigations

*Source: Addendum to GPT-5.2 System Card: GPT-5.2-Codex, OpenAI, December 18, 2025*

*PDF pages: 6-7*

---

<!-- page 6 -->

3

Product-Specific Risk Mitigations

3.1

Agent Sandbox

Codex agents are intended to operate within isolated, secure environments to minimize potential
risks during task execution. The sandbox method is determined by the interface, and differs
between using Codex locally or in the cloud.
When using Codex in the cloud, the agent runs with access to an isolated container hosted by
OpenAI, effectively its own computer with network access disabled by default. This containerized
environment prevents the agent from interacting with the user’s host system or other sensitive
data outside of its designated workspace.
When using Codex locally on MacOS, Linux, and Windows, the agent executes commands within
a sandbox by default. On MacOS, this sandboxing is enforced using Seatbelt policies, a built-in
MacOS feature. On Linux, a combination of seccomp and landlock is utilized to achieve similar
isolation. On Windows, users can use a native sandboxing implementation or benefit from
Linux sandboxing via Windows Subsystem for Linux. Users can approve running commands
unsandboxed with full access, when the model is unable to successfully run a command within
the sandbox.
These default sandboxing mechanisms are designed to:
• Disable network access by default: This significantly reduces the risk of prompt injection
attacks, data exfiltration, or the agent inadvertently connecting to malicious external
resources.
• Restrict file edits to the current workspace: This prevents the agent from making unauthorized modifications to files outside of the user’s active project, safeguarding critical system
files and avoiding unintended consequences.
While users have the flexibility to expand these capabilities (e.g., enabling network access to
specific domains), the default configurations are intentionally designed to provide a robust baseline
for risk mitigation.

3.2

Network Access

As part of our commitment to iterative deployment, we originally launched Codex cloud with a
strictly network-disabled, sandboxed task-execution environment. This cautious approach reduced
risks like prompt injection while we gathered early feedback. Users told us they understand these
risks and want the flexibility to decide what level of Internet connectivity to provide to the agent
during task execution.
For example, as the agent works, it may need to install or update dependencies overlooked
by the user during environment configuration. Giving the user the choice to enable internet
access–whether to a specific set of allowed sites, or to the internet at large–is necessary to unlock
a number of use cases that were previously not possible.
We enable users to decide on a per-project basis which sites, if any, to let the agent access while it
is running. This includes the ability to provide a custom allowlist or denylist. Enabling internet
5

<!-- page 7 -->
access can introduce risks like prompt injection, leaked credentials, or use of code with license
restrictions. Users should review outputs carefully and limit access to trusted domains and safe
HTTP methods. Learn more in the docs: https://developers.openai.com/codex/cloud/agentinternet

