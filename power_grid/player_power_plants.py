from power_grid.simple_types import Resource, PowerPlant, RequestError

class StoreResources:

    @staticmethod
    def can_store_resources(
        resources: list[Resource],
        powerplants: list[PowerPlant]
    ) -> bool:

        resource_counts: dict[Resource, int] = {}

        for resource in resources:
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        sorted_plants = sorted(
            powerplants,
            key=lambda plant: len(plant.acceptedResources)
        )

        for plant in sorted_plants:
            capacity = 2 * plant.resourceAmount

            for resource in plant.acceptedResources:
                stored = min(capacity, resource_counts.get(resource, 0))

                resource_counts[resource] = (
                    resource_counts.get(resource, 0) - stored
                )

                capacity -= stored

        return all(
            count == 0 for count in resource_counts.values()
        )


class UsePowerPlants:

    @staticmethod
    def number_of_suppliable_towns(
        resources: list[Resource],
        powerplants: list[PowerPlant]
    ) -> RequestError | int:
        resource_counts: dict[Resource, int] = {}

        for resource in resources:
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        sorted_plants = sorted(
            powerplants,
                key=lambda plant: len(plant.acceptedResources)
        )

        total_cities = 0

        for plant in sorted_plants:
            required = plant.resourceAmount

            for resource in plant.acceptedResources:
                used = min(required, resource_counts.get(resource, 0))

                resource_counts[resource] = resource_counts.get(resource, 0) - used
                required -= used
    
            if required != 0:
                return RequestError("Not enough resources")

            total_cities += plant.numberOfCities

        return total_cities

