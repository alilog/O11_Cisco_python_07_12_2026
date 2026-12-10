'''
Command line interface example in Python.
Usage:
    python O48_commandLine.py <arg1> <arg2> ...

    Example:
        python O48_commandLine.py arg1 arg2
'''
import sys

if __name__ == "__main__":
    # # illustration 1: basic argument handling
    # print("Arguments passed:", sys.argv[1:])
    # if len(sys.argv) < 3:
    #     print("Error: At least two arguments are required.")
    #     sys.exit(1)
    # print("First argument:", sys.argv[1])
    # print("Second argument:", sys.argv[2])


    # illustration 2: argparse
    # usage: python O48_commandLine.py <arg1> <arg2>
    import argparse

    parser = argparse.ArgumentParser(description="Example command line interface using argparse.")
    parser.add_argument("arg1", help="First argument : apple")
    parser.add_argument("arg2", help="Second argument : banana")
    args = parser.parse_args()

    print("Argparse - First argument expected apple:", args.arg1)
    print("Argparse - Second argument expected banana:", args.arg2)

    # to get help : 
    #     python O48_commandLine.py -h

