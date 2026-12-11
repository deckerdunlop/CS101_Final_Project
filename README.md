# CS101_Final_Project: Single Neuron Simulator


## Project Description

This program simulates the electrical activity of a single neuron using the Leaky Integrate-and-Fire (LIF) model. Users can enter different input currents and observe how they affect the neuron's membrane potential, spike times, and average firing rate over a duration of 50 milliseconds. The purpose of this project is to demonstrate how Python can be used to model the basic principles of neuronal behavior.


## How to Run the Program

1. Open the project in GitHub Codespaces.
2. Open the terminal.
3. Install Matplotlib with "pip install matplotlib" if it's not already installed. 
4. Run "python lif_neuron.py" in the terminal.
5. Enter an input current in nanoamperes (nA) when prompted.
6. View the numerical results in the terminal and open "neuron_simulation.png" to view the graph.


## Main Features

- Simulates neuronal activity using the LIF model.
- Allows the user to enter different input currents.
- Validates user input to prevent invalid entries.
- Models neuronal firing and resetting of the membrane potential.
- Calculates total spikes, spike times, and average firing rate.
- Generates and saves a graph of membrane potential over time.