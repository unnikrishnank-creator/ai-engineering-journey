# Write and run your first script using a variable, a loop, and a function to total your study minutes. Change a number and re-run it.

study_minutes = [30, 45, 60, 90, 120]  # List of study minutes for each session

def total_study_minutes(minutes_by_session):
    total = 0
    minutes = 0
    for minutes in minutes_by_session:
        total = total + minutes
    return total


print(f"Total study time: {total_study_minutes(study_minutes)} minutes")
