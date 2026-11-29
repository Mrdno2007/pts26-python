from power_grid.simple_types import Resource, PowerPlant, RequestError


def _accepted_resource_count(plant: PowerPlant) -> int:
    return len(plant.acceptedResources)


class StoreResources:

    @staticmethod
    def can_store_resources(
        resources: list[Resource],
        powerplants: list[PowerPlant]
    ) -> bool:

        resource_counts: dict[Resource, int] = {}

        resource: Resource
        for resource in resources:
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        sorted_plants: list[PowerPlant] = sorted(
            powerplants,
            key=_accepted_resource_count
        )

        plant: PowerPlant
        for plant in sorted_plants:
            capacity: int = 2 * plant.resourceAmount

            for resource in plant.acceptedResources:
                stored: int = min(
                    capacity,
                    resource_counts.get(resource, 0)
                )

                resource_counts[resource] = (
                    resource_counts.get(resource, 0) - stored
                )

                capacity -= stored

        count: int
        for count in resource_counts.values():
            if count != 0:
                return False

        return True


class UsePowerPlants:

    @staticmethod
    def number_of_suppliable_towns(
        resources: list[Resource],
        powerplants: list[PowerPlant]
    ) -> RequestError | int:

        resource_counts: dict[Resource, int] = {}

        resource: Resource
        for resource in resources:
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        sorted_plants: list[PowerPlant] = sorted(
            powerplants,
            key=_accepted_resource_count
        )

        total_cities: int = 0

        plant: PowerPlant
        for plant in sorted_plants:
            required: int = plant.resourceAmount

            for resource in plant.acceptedResources:
                used: int = min(
                    required,
                    resource_counts.get(resource, 0)
                )

                resource_counts[resource] = (
                    resource_counts.get(resource, 0) - used
                )

                required -= used

            if required != 0:
                return RequestError("Not enough resources")

            total_cities += plant.numberOfCities

        return total_cities