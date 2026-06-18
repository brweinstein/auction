# bidder.py
# Benjamin Weinstein

# This file contains definitions of the bidder classes and subclasses
# representing the optimal bidding strategy for each case, and a random bidder

from src.auction import Bid
import random

class BidderBase:
    bidder_id: int
    valuation: float

    def __init__(self, bidder_id: int, valuation: float):
        self.bidder_id = bidder_id
        self.valuation = valuation

    def bid(self, auction_history=None) -> Bid:
        raise NotImplementedError

# Optimal Strategy for Vickrey Auction
class TruthfulBidder(BidderBase):
    def bid(self, auction_history=None) -> Bid:
        return Bid(self.bidder_id, self.valuation)

# Optimal Strategy for First Price
class ShadedBidder(BidderBase):
    n_bidders: int

    def __init__(self, bidder_id: int, valuation: float, n_bidders: int):
        super().__init__(bidder_id, valuation)
        self.n_bidders = n_bidders

    def bid(self, auction_history=None) -> Bid:
        shaded = self.valuation * (self.n_bidders - 1) / self.n_bidders
        return Bid(self.bidder_id, shaded)

# Optimal Strategy for All-Pay
class AllPayShadedBidder(BidderBase):
    n_bidders: int

    def __init__(self, bidder_id: int, valuation: float, n_bidders: int):
        super().__init__(bidder_id, valuation)
        self.n_bidders = n_bidders

    def bid(self, auction_history=None) -> Bid:
        shaded = (self.n_bidders - 1) / self.n_bidders * (self.valuation ** self.n_bidders)
        return Bid(self.bidder_id, shaded)

# Purely Random Bidder
class RandomBidder(BidderBase):
    def bid(self, auction_history=None) -> Bid:
        return Bid(self.bidder_id, random.uniform(0, self.valuation))
