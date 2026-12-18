from bisect import insort
from typing import List


class Solution:
    def __init__(self, margin_ratio: float = 0.005, max_cuts_before_fallback: int = 3):
        self.margin_ratio = margin_ratio
        self.max_cuts_before_fallback = max_cuts_before_fallback
        self.last_reason = "heuristic"

    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        if n == 1:
            self.last_reason = "trivial"
            return (nums[0] + k) * cost[0]

        # 1-indexed prefix sums with sentinel 0
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        i = 0
        while i < n:
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]
            i += 1

        total_c = C[n]
        k_total_c = k * total_c

        def exact_cht() -> int:
            """O(n) exact solver via Convex Hull Trick (monotonic queue)."""
            dp = [0] * (n + 1)
            q = [0] * (n + 1)
            head = 0
            tail = 1  # q[0] = 0

            r = 1
            while r <= n:
                pr = P[r]
                cr = C[r]
                slope = pr + k

                # Pop dominated candidates from the front
                while tail - head >= 2:
                    a = q[head]
                    b = q[head + 1]
                    if (dp[b] - dp[a]) <= slope * (C[b] - C[a]):
                        head += 1
                    else:
                        break

                j = q[head]
                dp[r] = dp[j] + pr * (cr - C[j]) + k * (total_c - C[j])

                # Maintain strictly increasing slopes on the lower hull
                while tail - head >= 2:
                    a = q[tail - 2]
                    b = q[tail - 1]
                    if (dp[b] - dp[a]) * (cr - C[b]) >= (dp[r] - dp[b]) * (C[b] - C[a]):
                        tail -= 1
                    else:
                        break

                q[tail] = r
                tail += 1
                r += 1

            return dp[n]

        def dipole_delta(l: int, j: int, new_j: int, r: int) -> int:
            cl = C[l]
            pr1 = P[r + 1]
            cj1 = C[j + 1]
            cn1 = C[new_j + 1]
            return (
                k * (cj1 - cn1)
                + (cj1 - cl) * (pr1 - P[j + 1])
                - (cn1 - cl) * (pr1 - P[new_j + 1])
            )

        def straddle_delta(l: int, j: int, r: int) -> int:
            cl = C[l]
            pr1 = P[r + 1]
            cj = C[j]
            cj1 = C[j + 1]
            cj2 = C[j + 2]
            old_d = (k_total_c - k * cj1) - (cj1 - cl) * (pr1 - P[j + 1])
            new_d = (
                (k_total_c - k * cj) - (cj - cl) * (pr1 - P[j])
                + (k_total_c - k * cj2) - (cj2 - cj) * (pr1 - P[j + 2])
            )
            return new_d - old_d

        current_cost = (P[n] + k) * total_c
        cuts: List[int] = []

        while True:
            best_delta = float("inf")
            second_best_delta = float("inf")
            best_j = -1

            bounds = [-1] + cuts + [n - 1]
            b = 0
            num_batches = len(bounds) - 1
            while b < num_batches:
                l = bounds[b] + 1
                r = bounds[b + 1]
                cl = C[l]
                pr1 = P[r + 1]
                j = l
                while j < r:
                    cj1 = C[j + 1]
                    d = (k_total_c - k * cj1) - (cj1 - cl) * (pr1 - P[j + 1])
                    if d < best_delta:
                        second_best_delta = best_delta
                        best_delta = d
                        best_j = j
                    elif d < second_best_delta:
                        second_best_delta = d
                    j += 1
                b += 1

            threshold = self.margin_ratio * current_cost

            # Risk flag 1: Stopping near a kink
            if best_delta >= 0:
                if best_delta <= threshold:
                    self.last_reason = f"fallback: stopping margin ({best_delta} <= {threshold:.1f})"
                    return exact_cht()
                break

            # Risk flag 2: Top-2 negative impulses nearly tied
            if second_best_delta < 0 and (second_best_delta - best_delta) <= threshold:
                self.last_reason = (
                    f"fallback: top-2 margin ({second_best_delta - best_delta} <= {threshold:.1f})"
                )
                return exact_cht()

            insort(cuts, best_j)
            current_cost += int(best_delta)

            # Risk flag 3: High batch count where geometric lock-in grows
            if len(cuts) >= self.max_cuts_before_fallback:
                self.last_reason = f"fallback: cut count >= {self.max_cuts_before_fallback}"
                return exact_cht()

            # Local relaxation: dipole shifts (+/- 1) and 1-to-2 straddle moves
            improved = True
            while improved:
                improved = False

                m = 0
                while m < len(cuts):
                    l = 0 if m == 0 else cuts[m - 1] + 1
                    r = n - 1 if m == len(cuts) - 1 else cuts[m + 1]
                    j = cuts[m]

                    for new_j in (j - 1, j + 1):
                        if l <= new_j < r:
                            d = dipole_delta(l, j, new_j, r)
                            if d < 0:
                                cuts[m] = new_j
                                current_cost += d
                                improved = True
                                break
                    m += 1

                if not improved:
                    m = 0
                    while m < len(cuts):
                        l = 0 if m == 0 else cuts[m - 1] + 1
                        r = n - 1 if m == len(cuts) - 1 else cuts[m + 1]
                        j = cuts[m]

                        if l <= j - 1 and j + 1 < r:
                            d = straddle_delta(l, j, r)
                            if d < 0:
                                cuts[m : m + 1] = [j - 1, j + 1]
                                current_cost += d
                                improved = True
                                break
                        m += 1

        self.last_reason = "heuristic"
        return current_cost