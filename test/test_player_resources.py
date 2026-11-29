import unittest
from power_grid.interfaces import InterfacePlayerPowerPlantsPlayerResources
from power_grid.simple_types import PowerPlantNumber, Resource, RequestError
from power_grid.player_resources import PlayerResources

class PlayerPowerPlantsFake(InterfacePlayerPowerPlantsPlayerResources):
    # for the testing there will be a total of 5 power plants
    _power_plants: list[PowerPlantNumber]
    _power_plant_stats: dict[int, tuple[Resource, int, int]] = {
        1: (Resource.COAL, 2, 2),
        2: (Resource.OIL, 1, 2),
        3: (Resource.GARBAGE, 1, 3),
        4: (Resource.URANIUM, 2, 4),
        5: (Resource.OIL, 2, 3),
    }

    def __init__(self, power_plants: list[PowerPlantNumber]):
        self._power_plants = power_plants

    def remove_power_plant(self, ppn: PowerPlantNumber, new_resources: dict[Resource, int]) -> None | RequestError:
        if ppn in self._power_plants:
            self._power_plants.remove(ppn)
            return None
        else:
            return RequestError("Power plant with this number doesnt exist")

    def number_of_connectable_cities(self, resources: dict[Resource, int]) -> int:
        # in testing will only check if just one power plant can burn the resources
        power_plant: PowerPlantNumber
        for power_plant in self._power_plants:
            power_plant_stat: None | tuple[Resource, int, int] = self._power_plant_stats.get(power_plant.number)

            if power_plant_stat is not None:
                if resources[power_plant_stat[0]] >= power_plant_stat[1]:
                    return power_plant_stat[2]

        return 0

    def use_power_plant(self, ppns: list[PowerPlantNumber], resources_to_burn: dict[Resource, int]) -> int | RequestError:
        resources_that_should_burn: dict[Resource, int] = {
            Resource.COAL: 0,
            Resource.OIL: 0,
            Resource.GARBAGE: 0,
            Resource.URANIUM: 0
        }

        to_return: int = 0
        power_plant: PowerPlantNumber

        for power_plant in ppns:
            if power_plant not in self._power_plants:
                return RequestError("Can't use power plant player doesn't have")

            to_process: tuple[Resource, int, int] | None  = self._power_plant_stats.get(power_plant.number)
            if to_process is not None:
                to_return+=to_process[2]
                resources_that_should_burn[to_process[0]]+=to_process[1]
            else:
                return RequestError("Power plant with this number does not exist")

        if resources_that_should_burn != resources_to_burn:
            return RequestError("Resources planned to burn don't correspond to resources that have to be burned")

        return to_return

    def can_store_resources(self, resources: dict[Resource, int]) -> bool:
        storable_resources: dict[Resource, int] = {
            Resource.COAL: 0,
            Resource.OIL: 0,
            Resource.GARBAGE: 0,
            Resource.URANIUM: 0
        }

        power_plant: PowerPlantNumber
        for power_plant in self._power_plants:
            to_process: tuple[Resource, int, int] | None = self._power_plant_stats.get(power_plant.number)
            if to_process is not None:
                storable_resources[to_process[0]] += 2*to_process[1]
            else:
                return False
        
        return storable_resources == resources


if __name__ == "__main__":
    unittest.main()


class TestPlayerResources(unittest.TestCase):
    def SetUp(self):
        self.player_resources: PlayerResources = PlayerResources(PlayerPowerPlantsFake([PowerPlantNumber(2), PowerPlantNumber(3), PowerPlantNumber(5)]))

    def test_remove_power_plant(self):
        pass

    def test_number_of_connectable_cities(self):
        pass

    def test_buy_resources(self):
        pass

    def test_use_power_plant(self):
        pass
