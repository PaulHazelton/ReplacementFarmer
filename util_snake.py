# Completes a full zig zag cycle with no regard to apple position
# Returns: True if the cycle was completed, false otherwise (usually due to running into snake body)
def zig_zag() -> bool:

	# Vars ----

	size = get_world_size()

	# Locals ----

	def _north_or_south():
		if (get_pos_x() % 2 == 0):
			return North
		else:
			return South

	def _process_column(dir: Direction) -> bool:

		for y in range(size - 2):
			if not move(dir):
				return False

		return True

	# Processing ----

	if not move(North):
		return False

	for x in range(size - 1):
		if not _process_column(_north_or_south()):
			return False
		if not move(East):
			return False

	if not _process_column(_north_or_south()):
		return False

	if not move(South):
		return False

	for x in range(size - 1):
		if not move(West):
			return False

	return True

# Move one cell in the right direction following invariants.
# Assume that the invariants above have been followed so far.
# Make no assumptions about starting location
# Returns: True if we could move, false otherwise.
def zig() -> bool:

	end = get_world_size() - 1
	x, y = get_pos_x(), get_pos_y()

	# Consider corners first
	if (x == 0 and y == 0):
		return move(North)
	if (x == 0 and y == end):
		return move(East)
	if (x == end and y == end):
		return move(South)
	if (x == end and y == 0):
		return move(West)

	# Sort of like corners, just above bottom row
	if (y == 1 and x == 0):
		return move(North)
	if (y == 1 and x == end):
		return move(South)

	# Turn-around on the bottom
	if (y == 1 and x % 2 == 0):
		return move(North)
	if (y == 1 and x % 2 == 1):
		return move(East)

	# Turn-around on top row
	if (y == end and x % 2 == 0):
		return move(East)
	if (y == end and x % 2 == 1):
		return move(South)

	# Bottom row not in a corner
	if (y == 0):
		return move(West)

	# Normal up and down
	if (x % 2 == 0):
		return move(North)
	else:
		return move(South)

	return

def zig_2() -> Direction:

	end = get_world_size() - 1
	x, y = get_pos_x(), get_pos_y()

	# Consider corners first
	if (x == 0 and y == 0):
		return North
	if (x == 0 and y == end):
		return East
	if (x == end and y == end):
		return South
	if (x == end and y == 0):
		return West

	# Sort of like corners, just above bottom row
	if (y == 1 and x == 0):
		return North
	if (y == 1 and x == end):
		return South

	# Turn-around on the bottom
	if (y == 1 and x % 2 == 0):
		return North
	if (y == 1 and x % 2 == 1):
		return East

	# Turn-around on top row
	if (y == end and x % 2 == 0):
		return East
	if (y == end and x % 2 == 1):
		return South

	# Bottom row not in a corner
	if (y == 0):
		return West

	# Normal up and down
	if (x % 2 == 0):
		return North
	else:
		return South

def at_apple(apple_pos):
	return _points_are_equal(get_pos(), apple_pos)

def _points_are_equal(a: tuple[int, int], b: tuple[int, int]) -> bool:
	
	x1, y1 = a
	x2, y2 = b
	
	return x1 == x2 and y1 == y2

def get_pos() -> tuple[int, int]:
	return (get_pos_x(), get_pos_y())