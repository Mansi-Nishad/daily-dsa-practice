class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:

        # Set to store bulbs that are ON
        on = set()

        # Traverse each bulb in the given array
        for bulb in bulbs:

            # If bulb is already ON, switch it OFF
            if bulb in on:
                on.remove(bulb)

            # Otherwise, switch the bulb ON
            else:
                on.add(bulb)

        # Return bulbs in sorted ascending order
        return sorted(on)
