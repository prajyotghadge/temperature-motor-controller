#include <stdio.h>
#include <math.h>

#define READINGS 5

struct machine
{
    float temperature[READINGS];
    float average;
    int speed;
    int overheating;
};

float calculateAverage(const float temperature[])
{
    float sum = 0;
    for (int i = 0; i < READINGS; i++)
    {
        sum += temperature[i];
    }
    return sum / READINGS;
}

int calculateMotorSpeed(float temperature)
{
    if (temperature < 30)
        return 0;
    else if (temperature < 40)
        return 25;
    else if (temperature < 50)
        return 50;
    else if (temperature < 60)
        return 75;
    else
        return 100;
}

int main(void)
{
    while (1)
    {
        /* Reset the readings and overheating flag for each batch. */
        struct machine m1 = {0};

        for (int i = 0; i < READINGS; i++)
        {
            printf("Enter temperature %d (-1 to stop): ", i + 1);

            /* Read and validate the input in one operation. */
            if (scanf("%f", &m1.temperature[i]) != 1)
            {
                printf("Invalid input!\n");
                return 1;
            }

            /* Exit monitoring and discard any incomplete batch. */
            if (m1.temperature[i] == -1)
            {
                printf("Monitoring stopped.\n");
                return 0;
            }

            if (!isfinite(m1.temperature[i]) ||
                m1.temperature[i] < 0 || m1.temperature[i] > 150)
            {
                printf("Invalid temperature!\n");
                return 1;
            }

            if (m1.temperature[i] >= 80)
            {
                m1.overheating = 1;
            }
        }

        m1.average = calculateAverage(m1.temperature);
        m1.speed = calculateMotorSpeed(m1.average);

        if (m1.overheating)
        {
            m1.speed = 100;
            printf("WARNING: Overheating!\n");
        }

        printf("Average temperature: %.2f C\n", m1.average);
        printf("Motor speed: %d%%\n\n", m1.speed);
    }
}
