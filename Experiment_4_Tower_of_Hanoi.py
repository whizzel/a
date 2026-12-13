# Experiment No. 4: Tower of Hanoi


def tower_of_hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(f"Move Disk 1 from {source} to {destination}")
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary)
    print(f"Move Disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)


n = int(input("Enter number of disks: "))
if n < 1:
    raise ValueError("Number of disks must be at least 1.")

print("\nSequence of Moves:\n")
tower_of_hanoi(n, "A", "B", "C")
