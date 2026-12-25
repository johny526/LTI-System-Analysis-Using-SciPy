# LTI System Analysis Using Python and SciPy

## 1. Project Overview

This project demonstrates the analysis of Linear Time-Invariant (LTI) systems using Python and SciPy. It illustrates how different input signals produce corresponding output responses and how a system can be analyzed in both the time domain and frequency domain.

## 2. Objectives

- Understand the fundamental properties of LTI systems.
- Study impulse response and step response.
- Analyze system response using convolution.
- Study pulse and sinusoidal input responses.
- Analyze magnitude and phase responses.
- Visualize system behavior using Python.

## 3. Software and Libraries

- Python
- NumPy
- SciPy
- Matplotlib

## 4. Project Structure

```text
LTI-System-Analysis-Using-SciPy/
│
├── Codes/
│   └── lti_system_analysis.py
│
├── output/
│   ├── frequency_response.png
│   ├── impulse_response.png
│   ├── pulse_response.png
│   ├── sinusoidal_response.png
│   └── step_response.png
│
└── README.md
```

## 5. Analysis and Simulation Results

### 5.1 Impulse Response

The impulse response describes the output of an LTI system when an impulse is applied as the input.

![Impulse Response](output/impulse_response.png)

### 5.2 Step Response

The step response illustrates the system output when a unit step signal is applied.

![Step Response](output/step_response.png)

### 5.3 Pulse Response

The pulse response demonstrates the behavior of the system when a pulse signal is applied as input.

![Pulse Response](output/pulse_response.png)

### 5.4 Sinusoidal Response

The sinusoidal response illustrates the behavior of the system when a sinusoidal signal is applied.

![Sinusoidal Response](output/sinusoidal_response.png)

### 5.5 Frequency Response

The frequency response describes the magnitude and phase characteristics of the system over a range of frequencies.

![Frequency Response](output/frequency_response.png)

## 6. How to Run the Project

Install the required Python libraries:

```bash
pip install numpy scipy matplotlib
```

Run the Python script from the repository root:

```bash
python Codes/lti_system_analysis.py
```

## 7. Learning Outcomes

- Practical understanding of LTI system analysis.
- Understanding the relationship between input and output signals.
- Application of convolution in signal processing.
- Understanding time-domain and frequency-domain representations.
- Practical experience with SciPy and Matplotlib.

## 8. Conclusion

This project demonstrates how Python and SciPy can be used to analyze and visualize LTI system behavior. It provides a practical approach to understanding fundamental concepts in Signals and Systems.

## Author

Engineering Portfolio – Signals and Systems / SciPy Signal Processing Projects
