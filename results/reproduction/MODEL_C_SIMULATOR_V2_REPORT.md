# Model C-compliant Simulator v2 — Initial Validation

## Scope
This implementation samples generic contention events directly from the frozen Model C class-specific attempt probabilities.

## Protocol
- Configurations: K = 1, 2, 4; epsilon = 0.1, 0.2, 0.3.
- Independent runs/configuration: 15.
- Generic virtual contention events/run: 100,000.
- Tagged service cycles/class/run: 20,000.
- Frozen Model C event durations: T_success=2424 us; T_collision=2276 us. (Exp73 ACK=720 us is a separate historical timing campaign.)
- Seed namespace: 920000000.
- Model C fixed point solved with lambda=0.5 and tolerance 1e-12.

## Implementation boundary
- Attempts are generated as independent Bernoulli variables with class-specific probabilities tau_h and tau_s.
- Tagged collision probabilities follow the Model C finite-population equations.
- Idle, success, and collision event probabilities follow the Model C slot-event equations.
- Throughput uses the Model C event durations and aggregate success probability.
- Delay is a separate tagged renewal Monte Carlo: each retry stage is reached with probability p_i^q, uses a uniform backoff counter, and successful service cycles alone contribute to the mean.

## Interpretation
The slot-level sampler is aligned to Model C access, collision, event probabilities, and goodput within Monte Carlo uncertainty.
