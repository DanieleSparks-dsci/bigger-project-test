"""Closed intervals of integers
Daniele Sparks, 2023-04-03, CS 211
"""
class Interval:
    """An interval [m..n] represents the set of integers from m to n."""

    def __init__(self, low: int, high: int):
        """Interval(low, high) represents the interval [low..high]"""
        if low > high:
            raise ValueError("lowest value is greater than highest value")
        self.low = low
        self.high = high

    def contains(self, i: int) -> bool:
        """Integer i is within the closed interval"""
        if self.low <= i <= self.high:
            return (self.low, self.high)
      
    def overlaps(self, other: "Interval") -> bool:
        """i.overlaps(j) if i and j have some elements in common"""
        start = max(self.low, other.low)
        end = min(self.high, other.high)
        if start < end:
            return True
        return False
    def __eq__(self, other: "Interval") -> bool:
        """Intervals are equal if they have the same
        low and high bounds
        """
        return self.low == other.low and self.high == other.high

    def join(self, other: "Interval") -> "Interval":
        """Create a new Interval that contains the union of
        elements in self and other.
        Precondition: self and other must overlap.
        """
        assert(self.overlaps(other))
        return (max(self.low, other.low), min(self.high, other.high))
    
def __str__(self) -> str:
    """The textual format of an appointment is
    yyyy-mm-dd hh:mm hh:mm | description
    Note that this is accurate only if start and finish
    are on the same day.
    """
    date_iso = self.start.date().isoformat()
    start_iso = self.start.time().isoformat(timespec='minutes')
    finish_iso = self.finish.time().isoformat(timespec='minutes')
    return f"{date_iso} {start_iso} {finish_iso} | {self.desc}"
    

    