# Week 1.7, Session 2: Task 2 - logging

import logging

def calculate_average(scores):
    # add logging configuration    
    logging.basicConfig(filename='/workspaces/semester-1-jakesh/week1.7/session2/task2/log.txt', filemode='w', level=logging.DEBUG)
    
    # you can turn the logging off
    # logging.disable(logging.CRITICAL)
    
    logger = logging.getLogger()
    logger.info(f"calculate_average(): started")
    
    total_score = sum(scores)
    total_assignments = len(scores)
    
    logger.info(f"sum calculated as {total_score}")
    logger.info(f"length of assignements is {total_assignments}")
    
    average = total_score / total_assignments
    
    logger.info(f"Average is {average}")
    
    return round(average,2)

print(calculate_average([85, 90, 88]))
# Expected Output: 87.67
# Actual Output:   87.0