from dataclasses import dataclass
from math import log, log2, ceil
import random

from .contracts import LearningRow, Probe


@dataclass(frozen=True)
class IsolationBranch:
    count: int
    axis: int = -1
    edge: float = 0.0
    lower: 'IsolationBranch | None' = None
    upper: 'IsolationBranch | None' = None

    def length(self, signal: tuple[float,...]) -> float:
        node = self
        current = 0
        while node.lower is not None and node.upper is not None:
            node = node.lower if signal[node.axis] < node.edge else node.upper
            current += 1
        return current + harmonic_height(node.count)


def harmonic_height(size: int) -> float:
    if size <= 1:
        return 0.0
    if size <= 32:
        harmonic = sum(1/i for i in range(1,size))
    else:
        harmonic = log(size-1)+.5772156649+1/(2*(size-1))
    return 2*harmonic - 2*(size-1)/size


def isolate(values: list[tuple[float,...]], depth: int, ceiling: int, generator: random.Random) -> IsolationBranch:
    size = len(values)
    if depth == ceiling or size < 2:
        return IsolationBranch(size)
    columns = list(zip(*values))
    ranges = [(axis,min(col),max(col)) for axis,col in enumerate(columns) if max(col)-min(col) >= .00001]
    if not ranges:
        return IsolationBranch(size)
    axis, lower, upper = generator.choice(ranges)
    cut = lower+(upper-lower)*generator.uniform(.025,.975)
    left = [entry for entry in values if entry[axis]<cut]
    right = [entry for entry in values if entry[axis]>=cut]
    return IsolationBranch(size,axis,cut,isolate(left,depth+1,ceiling,generator),isolate(right,depth+1,ceiling,generator))


@dataclass(frozen=True)
class WashCycles:
    trees: tuple[IsolationBranch, ...]
    base: float
    sample: int

    def predict(self, probe: Probe) -> float:
        weighted = (sum(branch.length(probe.standard) for branch in self.trees)/len(self.trees))/self.base
        return 2 ** (-weighted)

    def describe(self) -> dict:
        counts = [tree.axis for tree in self.trees]
        return {'trees':len(counts),'subsample':self.sample,'depth_normalizer':self.base,
                'root_axis_counts':{str(item):counts.count(item) for item in sorted(set(counts))},'sampling_seed':4729}


def fit_estimator(rows: tuple[LearningRow, ...]) -> WashCycles:
    values = [row.probe.standard for row in rows]
    generator = random.Random(4729)
    sample = min(44,len(values))
    depth = ceil(log2(sample))
    trees = tuple(isolate(generator.sample(values,sample),0,depth,generator) for _ in range(39))
    return WashCycles(trees,harmonic_height(sample),sample)
