class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
            if len(nums1) < len(nums2):
                A, B = nums1, nums2
            else:
                B, A = nums1, nums2

            total = len(A) + len(B)
            half = total // 2
            
            l ,r = 0, len(A) - 1
            while True:
                mA = (l + r) // 2
                mB = half - mA - 2
                # A's left partition now is [0, m]
                # B's left partition is [0, half - m - 2]
                # but we need to verify that we got the correct partitions, because left partition (mergine both lefts) must be the smallest
                # so each element of B's left partition must be <= each element of A's right partition
                # and each element of A's left partition must be <= each element of B's right partition
                Aleftp_max = A[mA] if mA >= 0 else float('-inf')
                Arightp_min = A[mA + 1] if mA + 1 < len(A) else float('inf')
                Bleftp_max = B[mB] if mB >= 0 else float('-inf')
                Brightp_min = B[mB + 1] if mB + 1 < len(B) else float('inf')

                if Aleftp_max <= Brightp_min and Bleftp_max <= Arightp_min:
                    if total % 2:
                        return min(Arightp_min, Brightp_min)
                    else:
                        return (max(Aleftp_max, Bleftp_max) + min(Arightp_min, Brightp_min)) / 2
                elif Aleftp_max > Brightp_min:
                    r = mA - 1
                elif Arightp_min < Bleftp_max:
                    l = mA + 1

