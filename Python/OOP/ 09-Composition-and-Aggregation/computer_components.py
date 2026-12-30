class Processor:
    def __init__(self, processor_name):
        self.processor_name = processor_name

    def display(self):
        print("Processor:", self.processor_name)


class RAM:
    def __init__(self, ram_size):
        self.ram_size = ram_size

    def display(self):
        print("RAM:", self.ram_size, "GB")


class Computer:
    def __init__(self, processor_name, ram_size):
        self.processor = Processor(processor_name)
        self.ram = RAM(ram_size)

    def display(self):
        print("Computer Configuration:")
        self.processor.display()
        self.ram.display()


processor_name = input("Enter processor name: ")
ram_size = int(input("Enter RAM size in GB: "))

computer = Computer(processor_name, ram_size)
computer.display()
