# main.py
# Benjamin Weinstein

from src.auction import SecondPriceAuction, FirstPriceAuction, AllPayAuction, AuctionResult
from src.bidder import TruthfulBidder, ShadedBidder
from src.simulation import simulate
from src.verify_theory import verify_truthfulness, verify_bid_shading, verify_revenue_equivalence

N_BIDDERS = 5
N_SAMPLE_ROUNDS = 3

def print_results(results: list[AuctionResult]) -> None:
    for i, r in enumerate(results):
        print(f"Round {i+1}:")
        for bid in r.bids:
            print(f"  Bidder {bid.bidder_id} - Valuation: {r.valuations[bid.bidder_id]:.4f}, Bid: {bid.amount:.4f}")
        print(f"  Winner: Bidder {r.winner_id}")
        for bidder_id, amount in r.payments.items():
            print(f"  Bidder {bidder_id}: {amount:.4f}")
        print()

def run_samples() -> None:
    truthful = [TruthfulBidder(i, 0.5) for i in range(N_BIDDERS)]
    shaded = [ShadedBidder(i, 0.5, N_BIDDERS) for i in range(N_BIDDERS)]

    print("Second Price (Truthful)")
    print_results(simulate(truthful, SecondPriceAuction, N_SAMPLE_ROUNDS))

    print("First Price (Shaded)")
    print_results(simulate(shaded, FirstPriceAuction, N_SAMPLE_ROUNDS))

    print("All Pay (Shaded)")
    print_results(simulate(shaded, AllPayAuction, N_SAMPLE_ROUNDS))

def run_verifications() -> None:
    verify_truthfulness()
    verify_bid_shading()
    verify_revenue_equivalence()

if __name__ == "__main__":
    run_samples()
    run_verifications()
