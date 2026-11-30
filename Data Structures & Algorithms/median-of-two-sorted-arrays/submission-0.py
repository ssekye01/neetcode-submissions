class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def get_kth(A, B, k, a_start = 0, b_start = 0):
            a_len = len(A) - a_start
            b_len = len(B) - b_start

            if b_len == 0:
                return A[k - 1 + a_start]
            if a_len == 0:
                return B[k - 1 + b_start]
            
            if k == 1:
                return min(A[a_start], B[b_start])
            i = min(a_len, k // 2)
            j = min(b_len, k // 2)

            if A[a_start + i - 1] < B[b_start + j - 1]:
                return get_kth(A, B, k - i, a_start + i, b_start)
            return get_kth(A, B, k - j, a_start, b_start + j)
        total_length = len(nums1) + len(nums2)
        med_one = get_kth(nums1, nums2, (total_length) // 2)
        med_two = get_kth(nums1, nums2, (total_length // 2) + 1)

        if total_length % 2 == 0:
            return (med_one + med_two) / 2.0
        return float(med_two)
