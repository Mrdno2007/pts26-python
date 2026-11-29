from power_grid.simple_types import Resource, PowerPlant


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