SWYNEX Internship – Task 2

Simulate Firmware

1. Project Overview

This project implements a Python-based simulated sensor monitoring system. It reads sensor data from a CSV file, compares sensor readings against predefined thresholds, and generates corresponding sensor states.

2. Tools Used

- Python 3
- Python IDLE
- CSV input/output files
- Windows operating system

3. Implementation

The simulator performs the following operations:

1. Reads sensor records from the input CSV file.
2. Converts sensor values and thresholds into numerical values.
3. Compares sensor readings against thresholds.
4. Generates ALERT or NORMAL states.
5. Saves processed records into a separate output CSV file.
6. Rejects invalid records.

4. Threshold Logic

- If sensor value >= threshold: ALERT
- If sensor value < threshold: NORMAL

5. Validation Tests

Test| Expected result| Observed result
Normal input| 24 records processed| 24 records processed
Empty input| No crash, 0 records| No crash, 0 records
Invalid input| 1 valid, 1 rejected| 1 valid, 1 rejected

6. Assumptions

- Sensor values and thresholds must be numeric.
- Negative values are rejected by the simulator.
- Original input status values are preserved.
- ALERT and NORMAL are simulated states based on the threshold comparison.

7. Limitations

- This is a software simulation, not physical hardware firmware.
- No real sensors or microcontrollers are connected.
- Threshold values are taken from the supplied practice dataset.

8. How to Run

1. Install Python 3.
2. Keep simulator.py and practice-data.csv in the same folder.
3. Open simulator.py using Python IDLE.
4. Press F5 to run.
5. Check simulated-output.csv for the results.

9. Conclusion

The project demonstrates simulated sensor reading, threshold comparison, state generation, CSV output generation, and basic input validation.
