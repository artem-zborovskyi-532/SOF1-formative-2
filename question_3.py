# 3 (10 marks) Dictionary and I/O
#     The code must be written in the provided file question_3.py.
#     Write a function read_from_file(filename) that takes the pathname of a text file as
#     parameter and returns the content of the file into a dictionary.
#     The text file contains the time of athletes competing in a Women’s heptathlon event. However, for
#     simplicity we will be considering only three events out of the seven comprised in an heptathlon.
#     The format of the text file is as follow:
#         • Lines starting with # are comments and should be ignored.
#         • All other lines represent the data for a single athlete. The fields recorded on each line are
#             the athlete’s name, her 200m split time in seconds (that is the time recorded on the 200
#             metres race), 110m split time in seconds, and 800m split time in seconds. The fields are
#             separated by a comma.
#     The returned data has the following format:
#         • the data is a dictionary where the keys are athlete’s names and the values are dictionaries
#             containing the split times for that athlete.
#         • the dictionary containing the split times has the category of the recorded time as keys (i.e.
#         "200m", "800m", and "110m"), and the values are the recorded time in seconds for
#             that category (as float, not string).
#         • for example:
#             {’Ada Boole’:{’200m’:24.25,’800m’:143.01,’110m’:13.50},...}
#     The function must raise a ValueError if the file does not respect this format.

def read_from_file(filename:str) -> dict:
    try:
        with open(filename, "r") as f:
            output = {}
            for line in f:
                if line.startswith("#"):
                    continue

                data = line.rstrip('\n').split(", ")
                if len(data) != 4:
                    raise ValueError("Error: File does not respect the format of: name, 200m, 110m, 800m")
                
                name, split_200, split_110, split_800 = data

                output[name] = {
                    "200m": float(split_200),
                    "110m": float(split_110),
                    "800m": float(split_800)
                }
            return output
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        print("Error: You don't have permission to access this file.")
    except OSError as e:
        print(f"OS Error occurred: {e}")

base = "data-q3/"
fn1 = "correctDataFormat.txt"
fn2 = "dataTooFewFields.txt"
fn3 = "dataTooManyFields.txt"
fn4 = "dataWithoutComments.txt"

filename = base + fn4 
d = read_from_file(filename)
print(d)