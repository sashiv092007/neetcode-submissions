class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(arr, lb, m, ub, b):
            i = k = lb
            j = m + 1
            while i <= m and j <= ub:
                if arr[i] <= arr[j]:
                    b[k] = arr[i]
                    i += 1
                else:
                    b[k] = arr[j]
                    j += 1
                k += 1
            if i > m:
                while j <= ub:
                    b[k] = arr[j]
                    j += 1
                    k += 1
            else:
                while i <= m:
                    b[k] = arr[i]
                    i += 1
                    k += 1
            for s in range(lb, ub + 1):
                arr[s] = b[s]
        def merge_sort(arr, l, u, b):
            if not arr:
                return arr
            if l is None:
                l = 0
                u = len(arr) - 1
            if l < u:
                m = (l + u) // 2
                merge_sort(arr, l, m, b)
                merge_sort(arr, m + 1, u, b)
                merge(arr, l, m, u, b)

        b = [0] * len(nums)
        merge_sort(nums, 0, len(nums) - 1, b)
        return nums            

