# This is a sample Python script.
import subprocess

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# run files plot.py, barChar.py, piePlot.py, piePlotMultiple.py
def print_hi(name):
    subprocess.run(["python", "plot.py"])
    subprocess.run(["python", "barChar.py"])
    subprocess.run(["python", "piePlot.py"])
    subprocess.run(["python", "piePlotMultiple.py"])



# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
