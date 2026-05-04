print("📕Time complexity calculater")

num_loops = int(input("Enter the number of loops: "))

total_operations = 1

for i in range(num_loops):
    print("\nLoop", i + 1)

    operations = int(input("Enter the number of iterations in this loop: "))

    total_operations = total_operations * operations

    print("\nTotal Total time complexity(8n simple terms): O(", total_operations, ")")