import csv
import matplotlib.pyplot as plt
import numpy as np

# Function 1: File I/O - Writing and Reading from a Text File
# Writes a list of numbers to a file and then reads them back as a list of integers.
def write_and_read_txt(filename, numbers):
    # Write numbers to file
    with open(filename, 'w') as f:
        for num in numbers:
            f.write(str(num) + '\n')

    # Read numbers back from file
    read_numbers = []
    with open(filename, 'r') as f:
        for line in f:
            read_numbers.append(int(line.strip()))

    return read_numbers

# Test Data for Function 1
nums = [15, 25, 35, 45, 55]
result = write_and_read_txt("numbers.txt", nums)
print("Original:", nums)
print("Read back:", result)

# Function 2: File I/O - Writing and Reading from a CSV File
# Writes a list of lists to a CSV file and reads it back.
def write_and_read_csv(filename, data):
    # Write list of lists to CSV file
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)

    # Read list of lists back from CSV file
    read_data = []
    with open(filename, 'r', newline='') as f:
        reader = csv.reader(f)
        # Convert values back to int
        return [[int(x) for x in row] for row in reader]

# Test Data for Function 2
data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
result = write_and_read_csv("people.csv", data)
print("Original:", data)
print("Read back:", result)

# Function 3: Reading an Array from a File
# Reads a space-separated array from a text file and converts it to a NumPy array.
def read_array_from_file(filename):
    # Read array from file
    with open(filename, 'r') as file:
        data = []
        for line in file:
            row = [float(x) for x in line.strip().split()] # Split by spaces and convert to float
            data.append(row)   
    return np.array(data)

# Test Data for Function 3
test_data = ["1 2 3", "4 5 6", "7 8 9"]
# Write test data to file
with open("array_test.txt", 'w') as file: 
    for line in test_data:
        file.write(line + "\n") # Write each line to the file
result = read_array_from_file("array_test.txt")
print("Array read from file:", result)

# Function 4: Plotting Data with plot() and show()
# This function plots a given list of numbers as a line graph.
def plot_data(numbers):
    # Plot the numbers
    plt.plot(numbers)
    plt.title("Line Graph of Data")
    plt.xlabel("Index")
    plt.ylabel("Value")
    plt.show() 

# Test Data for Function 4
numbers = [10, 20, 15, 25, 30, 20, 40]
plot_data(numbers)
print("Plotted line graph for the given numbers.")

# Function 5: Density Plot
# This function takes a list of numbers and plots a density plot.
def plot_density(data):
    plt.hist(data, bins=50, density=True, alpha=1, color='Pink') 
    plt.title("Density Plot of Data")
    plt.xlabel("Value")
    plt.ylabel("Density")
    plt.show()

# Test Data for Function 5
data = np.random.normal(0, 1, 500) # Generate random data
plot_density(data)
print("Plotted density plot for the generated data.") 