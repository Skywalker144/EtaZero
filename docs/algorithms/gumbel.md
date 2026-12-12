# Gumbel search

[EtaZero](../../README.md) · [简体中文](gumbel_CN.md)

Gumbel search spends a fixed budget on a shortlist of moves. Select [Gumbel AlphaZero](../../configs/gaz_go) for real positions or [Gumbel MuZero](../../configs/gmz_go) for latent transitions.

## Root allocation

1. Evaluate the root once. With 33 visits and no scaling, up to 32 remain for actions.
2. Rank allowed candidates by log prior plus scaled Gumbel noise. Limit the initial set with `gumbelMaxConsideredActions`.
3. Allocate visits in sequential halving rounds. Re-rank with `log P + noise + transformed Q` and reduce the shortlist.
4. By default, choose the highest scoring move among those tied for the most completed visits. `gumbelSampleVisits` switches the play rule to sampling visits.

## Learning from unexpanded moves

For a visited edge use its value in the parent player's perspective. Missing values use a mixture of the raw network value and the prior-weighted mean of visited Q values. Only completed visits enter this mixture. Optional min–max scaling uses allowed actions. The scale includes `(gumbelCVisit + max child visits) × gumbelCScale`.

The policy target is `softmax(log P + transformed Q)` over allowed actions, including unexpanded ones. It excludes the random perturbation. With no child visits it reduces to the normalized prior. Q targets still require searched actions.

Below the root, use PUCT or select the largest deficit `π′(a) − (N(a)+pending(a))/(1+Σ(N+pending))`. Reservations affect concurrent allocation only. If symmetry pruning expands a representative into several report rows, count its visits once.

## Budgets

Disable graph search. At least one of `maxVisits` and `maxPlayouts` must give a finite positive bound below `2^50`, including after scaling. Time alone is insufficient. Pondering has its own limit. Compare [self-play noise](../../configs/algorithms/gumbel.cfg) with the [GTP profile](../../configs/algorithms/gumbel_gtp.cfg).

[Policy math](../../cpp/search/gumbel.cpp) · [Tree integration](../../cpp/search/searchgumbel.cpp)
