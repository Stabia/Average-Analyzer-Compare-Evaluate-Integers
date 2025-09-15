def comparetoavg(num1, num2, num3, average):
	'''
	Compares three integer values to the average and prints messages for 
each value: whether it is below, equal to, or above the average.

	Arguments:
		num1 (int): First number
		num2 (int): Second number
		num3 (int): Third number
		average (float): The calculated average of the three numbers
	'''
	count_equal = 0		#We initialize a counter variable count_equal to 0

	for num in [num1, num2, num3]:
		if abs(num - average) < 0.001:
			print(f'{num} is equal to the average')
			count_equal += 1
		elif num > average:
			print(f'{num} is above the average')
		else:
			print(f'{num} is below the average')

	print(f'{count_equal} value(s) is equal to the average\n')
