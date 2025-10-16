"""
Fix the following buggy code.
Try add this to your remote repo once you are done.
"""
import logging 
import sys
from pathlib import Path

# Write the log file next to this script (avoids C:\Windows\errors.log perms issue)
_logfile = Path(__file__).resolve().parent / "errors.log"
try:
	logging.basicConfig(
		filename=str(_logfile),
		level=logging.INFO,
		format='%(asctime)s - %(levelname)s - %(message)s',
		datefmt='%Y-%m-%d %H:%M:%S',
		filemode='a',
		encoding='utf-8',
	)
except (OSError, PermissionError):
	# Fallback so the program still runs even if file logging fails
	logging.basicConfig(
		stream=sys.stderr,
		level=logging.INFO,
		format='%(asctime)s - %(levelname)s - %(message)s',
		datefmt='%Y-%m-%d %H:%M:%S',
	)
	logging.warning("Could not open errors.log for writing; logging to stderr instead.")

if __name__ == '__main__':
	keep_going = True
	while keep_going:
		### FIXME what happens if you enter something that isn't an int?
		try:
			num1 = int(input('Enter numerator >> '))
			num2 = int(input('Enter denominator >> '))
			if not (isinstance(num1, int) or (isinstance(num2, int))): 
				raise Exception('Value Entered must be an integer!')
			### FIXME what happens if denom is 0?
			if (num2 == 0):
				raise ValueError('Cannot have denominator of 0!')
			result = num1 / num2 
			print(num1, '/', num2, '=', num1/num2)
			logging.info(f'Inputs: num1={num1}, num2={num2}, Output: {result}')
		except Exception as e: 
			logging.error(f"Inputs: num1= {locals().get('num1', None)}, num2={locals().get('num2', None)}, Error: {e}")
			print(f"Error{e}")
		### FIXME is this the best way to do this?
		### Should we be checking inputs?
		### What if something not y/n is entered?
		rerun = input('Keep going? [Y/n] >> ')
		if rerun not in ['Y', 'y', 'n', 'N']:
			raise Exception('Value Entered must be either Y/y or N/n')
		if rerun not in ['Y', 'y']:
			keep_going = False
		
		

