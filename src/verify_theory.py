# verify_theory.py
# Benjamin Weinstein

# This file checks truthfulness, bid shading, and revenue equivalence
#   the properties of the three auction formats against known equilibrium
#   results from economic theory.

from statistics import mean
import random

from src.auction import AllPayAuction, FirstPriceAuction, SecondPriceAuction
from src.bidder import AllPayShadedBidder, ShadedBidder, TruthfulBidder
from src.simulation import simulate

N_ROUNDS = 10000
N_BIDDERS = 5


def _truthful_bidders() -> list[TruthfulBidder]:
    return [TruthfulBidder(i, 0.0) for i in range(N_BIDDERS)]


def _shaded_bidders() -> list[ShadedBidder]:
    return [ShadedBidder(i, 0.0, N_BIDDERS) for i in range(N_BIDDERS)]


def _all_pay_bidders() -> list[AllPayShadedBidder]:
    return [AllPayShadedBidder(i, 0.0, N_BIDDERS) for i in range(N_BIDDERS)]


def _avg_bid_ratio(results) -> float:
    return mean(
        bid.amount / result.valuations[bid.bidder_id]
        for result in results
        for bid in result.bids
        if result.valuations[bid.bidder_id] > 0
    )


def _utility(result, bidder_id: int) -> float:
    if result.winner_id != bidder_id:
        return 0.0
    return result.valuations[bidder_id] - result.payments[bidder_id]


def verify_truthfulness(n_rounds: int = N_ROUNDS) -> None:
    truthful_payoffs = []
    shaded_payoffs = []

    for _ in range(n_rounds):
        valuations = {i: random.uniform(0, 1) for i in range(N_BIDDERS)}

        truthful_bids = [
            TruthfulBidder(0, valuations[0]).bid(),
            *[ShadedBidder(i, valuations[i], N_BIDDERS).bid() for i in range(1, N_BIDDERS)],
        ]
        shaded_bids = [
            ShadedBidder(0, valuations[0], N_BIDDERS).bid(),
            *[ShadedBidder(i, valuations[i], N_BIDDERS).bid() for i in range(1, N_BIDDERS)],
        ]

        truthful_result = SecondPriceAuction(truthful_bids).run(valuations)
        shaded_result = SecondPriceAuction(shaded_bids).run(valuations)

        truthful_payoffs.append(_utility(truthful_result, 0))
        shaded_payoffs.append(_utility(shaded_result, 0))

    truthful_avg = mean(truthful_payoffs)
    shaded_avg = mean(shaded_payoffs)

    print("Truthfulness in second-price auction")
    print(f"  truthful average payoff: {truthful_avg:.6f}")
    print(f"  shaded average payoff:   {shaded_avg:.6f}")
    print(f"  truthful >= shaded:      {truthful_avg >= shaded_avg}")
    print()


def verify_bid_shading(n_rounds: int = N_ROUNDS) -> None:
    results = simulate(_shaded_bidders(), FirstPriceAuction, n_rounds)
    observed = _avg_bid_ratio(results)
    expected = (N_BIDDERS - 1) / N_BIDDERS

    print("Bid shading in first-price auction")
    print(f"  observed average ratio: {observed:.6f}")
    print(f"  theoretical ratio:      {expected:.6f}")
    print(f"  difference:             {observed - expected:.6f}")
    print()


def verify_revenue_equivalence(n_rounds: int = N_ROUNDS) -> None:
    second_price = simulate(_truthful_bidders(), SecondPriceAuction, n_rounds)
    first_price = simulate(_shaded_bidders(), FirstPriceAuction, n_rounds)
    all_pay = simulate(_all_pay_bidders(), AllPayAuction, n_rounds)

    second_price_revenue = mean(sum(result.payments.values()) for result in second_price)
    first_price_revenue = mean(sum(result.payments.values()) for result in first_price)
    all_pay_revenue = mean(sum(result.payments.values()) for result in all_pay)

    print("Revenue equivalence")
    print(f"  second-price mean revenue: {second_price_revenue:.6f}")
    print(f"  first-price mean revenue:  {first_price_revenue:.6f}")
    print(f"  all-pay mean revenue:      {all_pay_revenue:.6f}")
    print()


if __name__ == "__main__":
    verify_truthfulness()
    verify_bid_shading()
    verify_revenue_equivalence()
