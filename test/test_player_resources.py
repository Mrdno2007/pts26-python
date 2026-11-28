import unittest
from power_grid.interfaces import InterfacePlayerPowerPlantsPlayerResources
from power_grid.simple_types import PowerPlantNumber, Resource, RequestError

class PlayerPowerPlantsFake(InterfacePlayerPowerPlantsPlayerResources):
    # for the sake of testing there will be a total of 5 power plants
    _power_plants: list[PowerPlantNumber]

    def __init__(self, power_plants: list[PowerPlantNumber]):
        self._power_plants = power_plants

    def remove_power_plant(self, ppn: PowerPlantNumber, new_resources: dict[Resource, int]) -> None | RequestError:
        assert False

    def number_of_connectable_cities(self, resources: dict[Resource, int]) -> int:
        assert False

    def use_power_plant(self, ppns: list[PowerPlantNumber],
                        resources_to_burn: dict[Resource, int]) -> int | RequestError:
        assert False