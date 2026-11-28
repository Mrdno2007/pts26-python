from power_grid.simple_types import Resource, PowerPlantNumber, RequestError

class PlayerResources:
    _resources: list[Resource] = []

    def __init__(self) -> None: # for unknown reasons that's the only constructor, which mypy flags for not having type annotation
        pass

    def remove_power_plant(self, ppn: PowerPlantNumber, removed_resources: list[Resource]) -> None | RequestError:
        pass

    def number_of_connectable_cities(self) -> int:
        return 0

    def buy_resources(self, resources: list[Resource]) -> None | RequestError:
        pass

    def use_power_plant(self, ppns: list[PowerPlantNumber], resources_to_burn: list[Resource]) -> int | RequestError:
        return 0