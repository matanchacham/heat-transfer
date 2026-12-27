class Body:

    def __init__(self, mass, heat_capacity, temperature):
        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def heat_add(self, dq):
        self.temperature = self.temperature + dq / (self.mass * self.heat_capacity)
        return self.temperature


if __name__ == "__main__":
    body = Body(100, 0.15, 200)
    print(body.heat_add(20))
    print(body.heat_add(-40))
    