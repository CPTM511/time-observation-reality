# How the self retains a history and how the future changes an inference

Three small reproducible models give precise meanings to the claims that the self integrates history, the future constrains the present and a self-model enables autonomy. We identify the additional premises needed for claims about experience itself. E2 denotes a proof within a model, E1 an observation in the literature and E7 a further philosophical claim.

## 1. Why might the same past fail to identify a unique present self?

Let x be an input and m a writable physical record. At each step of a given clock, $m_{j+1}=a_jm_j+b_j x_j$. Iteration gives

$$
m_n=m_0\prod_{j=0}^{n-1}a_j+
 \sum_{i=0}^{n-1}b_i x_i\prod_{j=i+1}^{n-1}a_j .
$$

The empty product is one. For the continuous limit take $a_j=1-\lambda\Delta t,\ b_j=\Delta t$, with input in units of memory per second and $\lambda\ge0$ the forgetting rate. The solution is $m(t)=e^{-\lambda t}m(0)+\int_0^t e^{-\lambda(t-s)}x(s)\,ds$. This formula already presupposes time. It cannot by itself establish that time arises from memory.

* For $a=b=1$ the sequences 10 and 01 end in the same state. With $a=1/2,b=1$ and zero initial state they yield 0.5 and 1 respectively. Changing the weights can preserve order. With continuous inputs, however, (1, 0) and (0, 0.5) both give 0.5. Infinite precision and restricted inputs may change the result. A fixed B-bit record must have collisions for more than $2^B$ histories.
* Synchronize two identical devices on one history, then give both the same copyable classical records m. If “the same person as before” is a transitive identity relation and the devices are distinct individuals, identical memories cannot make them both strictly identical to the original. Psychological continuity, causal inheritance and legal attribution ask different questions. We assume no ability to copy an arbitrary unknown quantum state.
* Let A and B be two public streams of reports. A central generator could draw from their joint distribution and distribute the results. Two machines with shared randomness could implement the same table. Passive reports alone cannot determine how many subjects there are. Random isolation of inputs and separate perturbations can test information flow. If both interpretations permit the identical physical implementation and differ only in their labels for subjects, even all physical interventions would leave those labels indistinguishable.

Count the strongly connected components of a directed graph of possible information flow. A one-way link between A and B gives two components. Adding arbitrarily weak feedback gives one, and removing it restores two. The count can jump while usable information in a finite observation window barely changes. A threshold, time window and task can define a practical boundary of communication. Why would a particular threshold identify the subject of experience? Two tasks can share nodes. Overlapping networks alone do not establish overlapping first-person perspectives.

**Empirical constraints.** [The case of K.C.](https://doi.org/10.1016/j.neuropsychologia.2004.10.007) separates personal episodic recollection from some semantic knowledge, limiting claims that a complete autobiographical memory supplies every function of the self. It cannot directly measure first-person identity across days. A [review of split-brain studies](https://doi.org/10.1007/s11065-020-09439-3) finds both integration and separation across tasks. Separate reports alone cannot establish exactly two subjects of experience. See the [debate on unity](https://plato.stanford.edu/entries/consciousness-unity/).

## 2. Why can knowing the outcome change what we infer about the present?

Let X be a stored fair bit and N an independent error bit equal to 1 with probability 0.1. Later $Y=X\oplus N$. Conditioning on Y=1 gives $P(X=1\mid Y=1)=0.9$. If we intervene by overwriting the last bit with 1, the earlier record still satisfies $P(X=1\mid\mathrm{do}(Y=1))=0.5$. Another model draws Y as a fair source and produces X with the same error mechanism. The joint table is identical but the interventions differ. Reading this second model as physical retrocausation would require an account of how future settings arise, how freely they can be manipulated and how they remain consistent with sealed records.

A final boundary also admits two readings. Conditioning complete histories gives $P(h\mid B)\propto P(h)\mathbf1_{B(h)}$ and can eliminate many possibilities. If B belongs to the laws of nature it might even prohibit certain settings. A controllable signal into the past requires two freely selectable later operations, identical earlier preparations and a difference readable earlier **without sorting by the later outcome**. Correlation, global consistency and communication into the past impose distinct requirements.

**Quantum version.** An unnormalized positive operator $\sigma_r$ represents the early record r. For every freely chosen later setting b, retain all outcomes y and assume the sum of the quantum operations preserves the trace. Then

$$
\sum_y P(r,y\mid b)=\sum_y\operatorname{tr}\mathcal E_{y|b}(\sigma_r)
  =\operatorname{tr}\sigma_r .
$$

This assumes the earlier preparation and record are independent of the later setting. Dropping undetected events changes the left side. A trace-preserving operation at a spacelike separated site similarly leaves the local marginal invariant under the partial trace. In [delayed-choice quantum erasure](https://arxiv.org/abs/1206.6578) and [delayed-choice entanglement swapping](https://arxiv.org/abs/1203.4834), correlations after sorting cannot by themselves establish control over a saved record. Coherent control of the order of operations also does not automatically provide this channel.

**Direct tests of anomalous guessing.** The first of the [three AMP–TPP studies](https://doi.org/10.1371/journal.pone.0335330) failed to reproduce the effect in its original direction. An exploratory analysis found 49.48% in the opposite direction. Testing that new direction, study two found 49.65% across 127,000 trials with reported p = 0.013. Study three found 50.07% across 217,800 trials with p = 0.496. Both results count. We checked the reported numbers without reacquiring the trial data. The sequence provides no reproducible source of future information and leaves open some possible theories of retrocausation.

## 3. Can a system identify its own errors?

A controller receives a target bit g and outputs command u. The actuator performs $y=u\oplus F$. The fault bit F is normally zero. A replay device outputs $u=g$. A calibrating controller first sends zero, observes noisy feedback $m=F\oplus N$ and then outputs $u=g\oplus m$. Assume the probe leaves F unchanged. With no faults or noise, both controllers perform equally well. Randomly flip the actuator with $P(F=1)=q$ and independent error rate e. The two success probabilities are $1-q$ and $1-e$ respectively. At q=0.5 and e=0.1, calibration gains 40 percentage points. Break the link between calibration and the actual fault and both return to 50%.

This excludes fixed replay. It does not establish a self. A four-row truth table with input $(g,m)$ reproduces the calibrator under all these interventions. A test for a richer self-model would need unfamiliar actuators, information costs, error predictions for unexecuted policies, targeted changes to internal variables and comparison with a general controller of equal capacity. If a lookup table still suffices, weaken the claim. No finite test can exclude a lookup table with unlimited resources. Quantum randomness alone also cannot explain goal-directed adjustment.

An [accumulator model of motor preparation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3479453/) provides an account without fixing the time of decision in advance. [Maoz and colleagues](https://elifesciences.org/articles/39787) compared arbitrary and deliberate choices, cautioning against extrapolating from arbitrary button presses to reasoned decisions. Prefrontal lesions and [dissociations between perceptual and memory metacognition](https://pubmed.ncbi.nlm.nih.gov/25100039/) support task-specific measurement. None settles metaphysical free will.

**Complete histories and fatalism.** Having one actual history is logically distinct from having a unique continuation under the past and the laws. A set of complete histories can carry a probability measure. Deterministic dynamics with unknown initial conditions can also yield probabilistic predictions. If decisions and feedback occur within a history, its full description includes their causal roles. It does not follow that the same events would occur if we removed those decisions. A further rule is still needed to explain why one possibility corresponds to present experience.
