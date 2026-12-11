class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        len1 = len(nums1) 
        len2 = len(nums2)
        med1 , med2 = 0,0
        totalSize = len1 + len2
        mid = (totalSize) // 2 + 1
        i = 0 
        j = 0

        for count in range(mid):
            med2 = med1
            if i < len1 and j < len2:
                if nums1[i] > nums2[j]:
                    med1 = nums2[j]
                    j += 1
                else:
                    med1 = nums1[i]
                    i += 1
            elif i < len1:
                med1 = nums1[i]
                i += 1
            else:
                med1 = nums2[j]
                j += 1
        if (totalSize) % 2 == 1:
            return float(med1)
        else:
            return (med1+med2) /2.0
