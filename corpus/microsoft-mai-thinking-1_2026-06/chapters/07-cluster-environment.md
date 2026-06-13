# 6 Cluster Environment (pp. 59-60)

6 Cluster Environment
MAI-Thinking-1 required a cluster environment that is composable enough to support rapid iteration across
data, model, training, evaluation, and serving components; scalable enough to test improvements at frontier
size; and reliable enough that measured gains in model quality remain the focus rather than infrastructure
noise.
We therefore treat the cluster environment as an active part of model development. In training, the objective is to maximize useful FLOPs per wall-clock day while preserving numerical correctness, deterministic
recovery, high MFU, and high goodput. During inference, the objective is to maximize useful tokens per
second and per watt while preserving quality, long-context correctness, predictable latency, and deployment
efficiency. The same systems principles apply in both regimes: topology matters, memory movement matters, silent correctness failures are unacceptable, and aggregate throughput is only useful when it translates
into reliable model progress or reliable serving capacity.
This section describes three parts of that environment. Sec. 6.1 describes how the training cluster converted raw accelerator capacity into a stable experimental substrate. Sec. 6.2 describes the stability, determinism, and goodput metrics used to measure whether allocated GPUs were producing useful learning
progress. Sec. 6.3 briefly describes inference results from running MAI-Thinking-1 on Microsoft’s MAIA200 hardware (Microsoft, 2026).

6.1 Training Cluster
The cluster was designed as a system-level optimization problem. The required compute envelope was derived from scaling-law estimates, data quality targets, token budget, and observed training efficiency. Infrastructure planning then translated that envelope into usable FLOPs across datacenter power and cooling,
GPUs, CPUs, scale-up NVLink domains, scale-out InfiniBand fabric, storage, system software, diagnostics,
scheduling, checkpointing, and observability.
The planning target was not theoretical peak FLOPs alone. Long-running training jobs lose useful capacity to MFU loss, checkpoint overhead, recomputation, hardware attrition, maintenance, validation workloads, and recovery buffers. We therefore optimized for usable training capacity: the fraction of delivered
hardware that could be scheduled, kept healthy, driven at high MFU, and recovered quickly when failures
occurred.
MAI-Base-1 was trained on a single logical cluster with 8K GB200 GPUs, and the MAI-Thinking-1 RL
climb was run with 4.6K GB300s. This reduced experimental variance by keeping the run on a homogeneous accelerator generation, within known-good rack health boundaries, under stable scheduler behavior,
and close to predictable storage paths. The broader lab environment included H100, GB200, and GB300
systems for development, validation, comparative profiling, and next-generation bring-up, but the main run
prioritized locality, topology stability, and operational homogeneity.
More details about our cluster environment are in Appendix L.

6.2 Training Stability, Determinism and Goodput Metrics
Training stability was measured by the cluster’s ability to keep the job stepping productively, recover quickly
from failures, and preserve numerical correctness across restart paths. We tracked both visible failures
and silent efficiency losses. Visible failures included crashloops, node failures, InfiniBand and NVLink
link flaps and link downs, out-of-memory errors, pod terminations, checkpoint stalls, and manual requeues.
Silent efficiency losses included MFU degradation, recomputation, long startup paths, slow actor scheduling, checkpoint-induced stalls, degraded memory behavior, and fabric conditions that did not immediately
crash the job but reduced useful throughput.
Determinism was treated as a first-class infrastructure property. At frontier scale, deterministic training

59

is not only a model-code concern. It depends on the correctness and stability of the full execution substrate.
The cluster must eliminate silent data corruption (Hochschild et al., 2021; Dixit et al., 2021), keep communication topology stable, prevent unhealthy devices and links from entering the job, and preserve the order
of floating-point reductions and accumulations across checkpoint and restart boundaries.
Goodput was the primary production KPI. We define goodput as the ratio of ideal training duration to
actual wall-clock duration (Jiang et al., 2024; Grattafiori et al., 2024), with the gap decomposed into overhead
categories. This framing made the cost of failure explicit. A failure did not only cost the time until restart. It
could also force recomputation since the last durable checkpoint, trigger startup and actor-scheduling delays,
perturb placement, block checkpoint progress, or cause lower MFU after recovery. Similarly, an MFU drop
was treated as a production incident even when the job continued running, because the cluster was still
consuming allocated GPU-hours while producing less training progress than expected.
6.2.1 MFU and Goodput
The broader pattern was a transition from reliability to efficiency. The first layer of improvement came
from reducing interruptions like crashloops, node failures, link flaps, requeues, out-of-memory (OOM) errors, and checkpoint stalls. The second and harder layer came from eliminating silent goodput loss like MFU
degradation, recomputation, long startup paths, slow process scheduling, checkpoint-induced stalls, and degraded network or memory behavior. At frontier scale, both layers mattered because every hour of overhead
compounded across thousands of GPUs. The operating goal was to treat goodput as the primary production KPI: every failure mode, runtime slowdown, checkpoint event, and MFU regression had an owner, a
detection signal, a prevention path, and a quantified impact on usable FLOPs.
MAI-Base-1 pre-training run reached 90.0% goodput at 8K GPUs, despite being larger than earlier pretraining runs. Total overhead dropped to 51 hours. Recomputation, the time spent reproducing previouslycomputed steps after falling back to a checkpoint, fell to 6.5 hours, only 15% of overhead. Non-stepping
time dropped to 14 hours, or 27% indicating that the system became much better at staying alive, avoiding
repeated rework, and recovering without long manual intervention. However, the final run also showed the
next bottleneck clearly. MFU drop overhead became the largest single remaining category, at 18 hours and
35% of overhead. This was driven by checkpointing, network degradation, memory pressure, and hardware
health transitions. The failure trends also improved but did not disappear.

6.3 Inference Efficiency and Model Deployment
As reasoning models become increasingly important, inference cost, latency, and serving scalability emerged
as key constraints on deployment. We therefore treated inference efficiency as a first-class objective throughout the development of the model, pursuing opportunities across the stack: model architecture, serving
engine, and even choice of hardware for deployment.
To improve our performance per watt, we implemented MAI-Thinking-1 on Microsoft’s MAIA-200
hardware. Compared to a GB200-based deployment, MAIA-200 delivers over 40% higher token generation throughput under the same rack power budget. This improvement in performance per watt enables
more efficient utilization of datacenter power and supports serving larger inference workloads at scale.

6.4 Sustainability and Community‐First AI Infrastructure Initiatives
It is important to us that the development of AI is sustainable socially, environmentally, and within the
communities that our infrastructure is built and operated. Microsoft is committed to being carbon negative,
water positive, zero waste, and to protecting ecosystems. In 2025, the company met a milestone on this
journey by matching 100% of our annual global electricity consumption with renewable energy.
MAI-Thinking-1 was primarily trained on Microsoft-owned infrastructure in Phoenix, AZ and posttrained in Dallas, TX. Phoenix sites have been built to meet LEED Gold Certification standards, recognizing

60

excellence in environmental sustainability and energy efficiency. As one example, our backup generators
here use a renewable diesel that reduces net carbon emissions compared to a traditional petroleum-based
diesel.
Microsoft’s Community-First AI Infrastructure initiative commits to minimizing environmental impact
and investing in the communities where it builds and operates. This approach is grounded in close partnership with Phoenix-area utilities, water authorities, and conservation organizations to strengthen shared
infrastructure while reducing overall system demand.
Microsoft has committed more than $50M to growing public water assets, including a municipal water
storage facility with the City of Goodyear, alongside funding for water and wastewater pipeline extensions
and broader system upgrades that benefit the community. These investments are paired with conservation
efforts in collaboration with partners such as the Gila River Water Storage system and The Nature Conservancy, helping recharge groundwater and improve basin-level efficiency.
At the same time, Microsoft is investing in long-term workforce development through its Datacenter
Academy hosted at Estrella Mountain Community College and Glendale Community College, ensuring that
infrastructure growth in Phoenix translates into durable economic opportunity for the community.

