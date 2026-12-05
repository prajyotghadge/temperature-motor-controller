# Temperature-Based Automatic Motor Controller

A beginner C programming project that simulates the cooling-speed control logic of a temperature-monitored machine. It demonstrates modular programming, arrays, structures, conditional control, continuous monitoring and input validation.

## Features

- Collects five manually entered temperature readings per batch.
- Calculates average temperature and selects a cooling speed command.
- Overrides the command to 100% and prints a warning if any sample is at least 80°C.
- Repeats monitoring until the user enters `-1` (an incomplete batch is discarded).
- Rejects unsuccessful numeric conversions, non-finite values and temperatures outside 0–150°C.
- Resets the overheating flag at the start of each batch.

## Control logic

| Average temperature (°C) | Speed command |
| --- | ---: |
| Below 30 | 0% |
| 30 to below 40 | 25% |
| 40 to below 50 | 50% |
| 50 to below 60 | 75% |
| 60 and above | 100% |

If any reading reaches 80°C, the controller commands 100% regardless of the average.

```mermaid
flowchart TD
    A[Initialise new batch] --> B[Read temperature]
    B --> C{Valid numeric input?}
    C -->|No| D[Report error and exit]
    C -->|Yes| E{Stop command -1?}
    E -->|Yes| F[Stop monitoring]
    E -->|No| G{Finite and in range?}
    G -->|No| D
    G -->|Yes| H[Store reading and update overheat flag]
    H --> I{Five readings collected?}
    I -->|No| B
    I -->|Yes| J[Calculate average and speed]
    J --> K{Overheat flag set?}
    K -->|Yes| L[Override speed to 100 percent and warn]
    L --> M[Display result]
    K -->|No| M
    M --> A
```

## Run the project

Use any C11-compatible online compiler, or compile locally using GCC:

```sh
gcc -std=c11 -Wall -Wextra -Werror -pedantic temperature_motor_controller.c -o controller -lm
```

Run `./controller` on Linux/macOS or `controller.exe` on Windows (with GCC installed).

### Example

```text
Enter temperature 1 (-1 to stop): 30
Enter temperature 2 (-1 to stop): 30
Enter temperature 3 (-1 to stop): 30
Enter temperature 4 (-1 to stop): 30
Enter temperature 5 (-1 to stop): 85
WARNING: Overheating!
Average temperature: 41.00 C
Motor speed: 100%

Enter temperature 1 (-1 to stop): -1
Monitoring stopped.
```

## Testing

The final C version was compiled using GCC with strict warning flags and passed 23 automated console tests, covering threshold boundaries, mixed readings, overheating override, flag reset, termination, invalid inputs, NaN, infinity and end of input. See `test_results.txt` for the recorded results.

To repeat the tests on a machine with Python 3 and GCC:

```sh
python test_controller.py
```

## Scope and limitations

This is a console-based software simulation, not an implemented hardware controller. The temperatures are manually entered and the speed is a percentage command, not measured RPM. Thresholds and the 0–150°C operating range are illustrative. Monitoring is performed in batches, so the override is evaluated only once five readings have been collected. Invalid input exits the simulation; an actual controller would require a defined safe fault response. The beginner implementation uses `scanf`, which accepts numeric prefixes and whitespace-separated tokens rather than strictly validating full input lines; robust firmware would need stronger parsing or validated sensor data. It is not intended for safety-critical use.

## Future development (not implemented)

- ESP32 simulation and sensor input
- PWM output through a suitable motor driver
- Non-blocking sampling and immediate fault handling
- Hysteresis and filtering for stable speed commands
- MQTT telemetry and data logging
