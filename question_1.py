# 1 (10 marks) Basic Programming Structure
#     The code must be written in the provided file question_1.py.
#
#     The scenario for this question is about computing the score of an athlete in a given track event.
#     We need to convert a time in seconds into points. The formula is:
#     points = a(b − time)^c
#     where time is the time in seconds of the athlete for that event. a, b and c are parameters that
#     vary depending on the event (see Table 1). The value of points must be rounded down to a
#     whole number after applying the respective formula (e.g. 499.999 points becomes 499). If the
#     value of points is less than 0, then 0 should be returned instead.
#
#       Women’s events          a       b       c
#           200m            4.99087     42.5    1.81
#           800m            0.11193     254.0   1.88
#           110m            9.23076     26.7    1.835
#
#     Table 1: Constants a, b and c for each event.
#
#     Write a function track_points(time, eventParameters) which takes a float
#     parameter time representing the athlete’s time in seconds, and a tuple containing the event’s
#     parameters (a, b, c) in that order. The method returns an int representing the points scored for
#     that event using Equation 1. The method raises a ValueError if eventParameters does
#     not have exactly 3 values.
#     For example:
#         • 200 metres time of 22.83 seconds corresponds to 1,096 points
#         • 110 metres hurdles time of 12.54 seconds corresponds to 1,195 points
#         • 800 metres time of 128.65 seconds (i.e. 02:08.65) corresponds to 984 points

def track_points(time:float, eventParameters:tuple[float, float, float]) -> int:
    if len(eventParameters) != 3:
        raise ValueError("Number of event parameters must be equal to 3.")
    
    (a, b, c) = eventParameters

    base = b - time
    if base < 0:
        return 0

    points = a * pow(base, c)

    if points < 0:
        return 0
    
    return int(points // 1)

time_1 = 22.83
time_2 = 12.54
time_3 = 128.65
params_200 = (4.99087, 42.5, 1.81)
params_800 = (0.11193, 254.0, 1.88)
params_110 = (9.23076, 26.7, 1.835)
print(track_points(time_1, params_200))
print(track_points(time_2, params_110))
print(track_points(time_3, params_800))