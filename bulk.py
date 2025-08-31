import random
import sys
import argparse
countHit = 0
count = 0
sum=0
parser = argparse.ArgumentParser(description="Roll x amount of x dice")

# Define the three required arguments
parser.add_argument("--amount", required=True, help="Amount of dice")
parser.add_argument("--passAmount", required=False, default=0, help="Required amount to pass")
parser.add_argument("--min", required=False, default=1, help="minimum value of dice")
parser.add_argument("--max", required=False, default=20, help="max value of dice")
parser.add_argument("--sum", required=False, action="store_true", help="adding value of all dice")

# Parse the arguments
args = parser.parse_args()
for i in range (int(args.amount)):
    dice = random.randrange(int(args.min),int(args.max)+1)
    sum = sum + dice
    if(int(args.passAmount) != 0):
        if(dice >= int(args.passAmount)):
            print("Hit with", dice)
            countHit = countHit + 1
    else:
        print("Rolled", dice)
        countHit = countHit + 1
    if(dice <= 1):
        print("Nat 1")

if(int(args.passAmount) != 0):
    print("Hits:", countHit)
if(args.sum):
    print("Sum:",sum)
