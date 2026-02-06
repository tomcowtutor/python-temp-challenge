import os

os.system("cls")  # windows
# os.system("clear")  # linux/macOS


# For each temperature, print a message based on these rules:
# If the temperature is below 10: Print COLD
# If the temperature is between 10 and 30 inclusive: Print NORMAL
# If the temperature is above 30: Print HOT


# temperatures = [12, 28, 35, 5, 42, 18]

# for temperature in temperatures:
#     if temperature < 10:
#         print("COLD")
#     elif temperature >= 10 and temperature <= 30:
#         print("NORMAL")
#     else:
#         print("HOT")


# Rules:
# Keep track of how many times HOT appears.
# If HOT appears two times: Print HEAT WARNING and stop the loop immediately.
# Per Temperature Check (in order):
# If the temperature is below 10: Print COLD
# If the temperature is between 10 and 30 inclusive: Print NORMAL
# If the temperature is above 30: Print HOT
# If the temperature is below 0:
#       Print INVALID READING and skip the rest of the loop for that value.


# Optional extension
# Calculate the average of the valid temperatures.
# Ignore INVALID readings when calculating.

# Final challenge
# include a feature that allows users to input a custom list of temperatures


temperatures = []

valid_temperatures = []

hot_count = 0


while True:
    user_input = input("Enter temperature (or type 'stop' to finish): ")

    if user_input.lower() == "stop":
        break

    try:
        temperature = int(user_input)  # convert input into integer
        temperatures.append(temperature)
    except ValueError:
        print("Please enter a valid number or 'stop'.")


for temperature in temperatures:
    if temperature < 0:
        print("INVALID READING")
        continue
    valid_temperatures.append(temperature)

    if temperature < 10:
        print("COLD")
    elif temperature <= 30:
        print("NORMAL")
    else:
        print("HOT")
        hot_count += 1

    # if hot_count == 2:
    #     print("HEAT WARNING")
    #     break


print("Valid temperatures: ", valid_temperatures)

if valid_temperatures:
    average = sum(valid_temperatures) / len(valid_temperatures)
    print("Average temperature:", average)
else:
    print("No valid temperatures to calculate average.")
