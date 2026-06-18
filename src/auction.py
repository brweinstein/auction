# auction.py
# Benjamin Weinstein

# This file contains the definition of the general auction class and
# three subclasses for First-Price, Second-Price and All-pay auctions.

import random

# Represent individual bids
class Bid:
    bidder_id: int
    amount: float

    def __init__(self, bidder_id: int, amount: float):
        self.bidder_id = bidder_id
        self.amount = amount


class AuctionResult:
    def __init__(self, winner_id: int, payments: dict, bids: list, valuations: dict):
        self.winner_id = winner_id
        self.payments = payments
        self.bids = bids
        self.valuations = valuations

# Main auction class
class AuctionBase:
    bids: list[Bid]

    def __init__(self, bids: list[Bid]):
        self.bids = bids if bids is not None else []

    def place_bid(self, bid: Bid) -> None:
        self.bids.append(bid)

    def find_winner(self) -> Bid:
        winners = []
        mx = -1

        for bid in self.bids:
            if bid.amount == mx:
                winners.append(bid)
            elif bid.amount > mx:
                winners = [bid]
                mx = bid.amount

        if len(winners) > 1:
            return random.choice(winners)
        else:
            return winners[0]

    def compute_payments(self, winner) -> dict[int, float]:
        raise NotImplementedError

    def run(self, valuations: dict) -> AuctionResult:
        winner = self.find_winner()
        payments = self.compute_payments(winner)
        return AuctionResult(winner.bidder_id, payments, self.bids, valuations)

# Three subclasses for each auction type

# First Price
class FirstPriceAuction(AuctionBase):
    def compute_payments(self, winner) -> dict[int, float]:
        payments = {}
        for bid in self.bids:
            if bid.bidder_id == winner.bidder_id:
                payments[bid.bidder_id] = winner.amount
            else:
                payments[bid.bidder_id] = 0.0
        return payments

# Second Price (Vickrey)
class SecondPriceAuction(AuctionBase):
    def compute_payments(self, winner) -> dict[int, float]:
        payments = {}
        sorted_bids = sorted(self.bids, key=lambda b: b.amount, reverse=True)
        second_price = sorted_bids[1].amount if len(sorted_bids) > 1 else winner.amount
        for bid in self.bids:
            if bid.bidder_id == winner.bidder_id:
                payments[bid.bidder_id] = second_price
            else:
                payments[bid.bidder_id] = 0.0
        return payments 

# All Pay
class AllPayAuction(AuctionBase):
    def compute_payments(self, winner) -> dict[int, float]:
        payments = {}
        for bid in self.bids:
            payments[bid.bidder_id] = bid.amount
        return payments
        
