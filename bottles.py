def bottle_song():
	num = 99
	while num == 99:
		print(num, "bottles of beer on the wall",num, "bottles of beer.")
		num = num - 1
	while num > 1:
		print("Take one down and pass it around",num, "bottles of beer on the wall.")
		print(num, "bottles of beer on the wall,",num, "bottles of beer.")
		num = num - 1
	if num == 1:
		print("Take one down and pass it around, 1 bottle of beer on the wall.")
		print("1 bottle of beer on the wall, 1 bottle of beer.")
		print("Take one down and pass it around, no more bottles of beer on the wall.")
		print("No more bottles of beer on the wall, no more bottles of beer.")
		print("Go to the store and buy some more, 99 bottles of beer on the wall.")

bottle_song()

####kldjsfalkfdajalskdfjdfls