class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        hs = set()

        for bulb in bulbs:
            if bulb not in hs:
                hs.add(bulb)
            else:
                hs.remove(bulb)
        

        return sorted(hs)        