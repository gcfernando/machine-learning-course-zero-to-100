from dataclasses import dataclass

class CountRule:
    def __init__(self, limit: int):
        self.limit = limit

    def needs_review(self, count: int) -> bool:
        return count >= self.limit

class ManualReviewRule(CountRule):
    def label(self, count: int) -> str:
        if self.needs_review(count):
            return "review"
        return "keep"

@dataclass
class Parcel:
    order_id: str
    items: int

parcel = Parcel("P2", 4)
rule = ManualReviewRule(4)
print(parcel.order_id, rule.label(parcel.items))
pair = ("P2", 4)
print(pair[1])
seen = {"P1", "P1", "P2"}
print(sorted(seen))
counts = [2, 4, 6]
print([count + 1 for count in counts])
iterator = iter(counts)
print(next(iterator))
print(list(iterator))
def one_at_a_time(values):
    for value in values:
        yield value + 1
print(list(one_at_a_time(counts)))
