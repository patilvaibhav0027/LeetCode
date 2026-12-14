class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:

        common ={}
        for name in list1:
            if name in list2:
                common[name]=list1.index(name) + list2.index(name)

        smallest_sum = min(common.values())

        result=[]
        for name, total in common.items():
            if total == smallest_sum:
                result.append(name)

        return result