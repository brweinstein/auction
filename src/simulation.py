# simulation.py
# Benjamin Weinstein

# This file contains the main simulation for the auctions

import random
from collections.abc import Sequence

from src.auction import AuctionBase, AuctionResult, Bid
from src.bidder import BidderBase


def simulate(
    bidders: Sequence[BidderBase], auction_class: type[AuctionBase], n_rounds
) -> list[AuctionResult]:
    auction_history = []

    for _ in range(n_rounds):
        bids: list[Bid] = []
        valuations = {}
        for bidder in bidders:
            bidder.valuation = random.uniform(0, 1)
            valuations[bidder.bidder_id] = bidder.valuation
            bids.append(bidder.bid(auction_history))

        result = auction_class(bids).run(valuations)
        auction_history.append(result)
    return auction_history
