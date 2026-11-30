from itertools import combinations

from power_grid.simple_types import Resource, PowerPlant, RequestError
from power_grid.use_power_plants import UsePowerPlants


class MaximumNumberOfUsablePowerPlants:

    @staticmethod
    def number_of_suppliable_towns(
        resources: list[Resource],
        powerplants: list[PowerPlant]
    ) -> int:

        maximum: int = 0

        size: int
        selected_plants: tuple[PowerPlant, ...]

        for size in range(1, len(powerplants) + 1):
            for selected_plants in combinations(powerplants, size):

                result: int | RequestError = (
                    UsePowerPlants.number_of_suppliable_towns(
                        resources,
                        list(selected_plants)
                    )
                )

                if isinstance(result, int):
                    maximum = max(maximum, result)

        return maximum