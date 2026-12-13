class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
              seen={}
              sol=[]
              for num in nums:
                    if num in seen:
                          seen[num]+=1
                    else:
                          seen[num]=1
              sorted_seen=dict(sorted(seen.items(), key=lambda x:x[1],reverse=True))
              return list(sorted_seen.keys())[:k]