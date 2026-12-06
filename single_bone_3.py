# Notes:
# Assume an even size field.
# 
# The normal zig zag algorithm:
# Go all the way up, right one, all the way down but leave the bottom row empty, right one, repeat.
# Repeat that until you get to the rightmost end, then use the bottom row to go back to 0,0
# 
# Invariants:
# - If in row 0, move left all the way back to 0,0.
# - If in row >0, move only right up or down.
# - If in rightmost column, move only down.
# 
# How we make it faster:
# 
# If snake length is too long, just fall back to the normal zig zag algorithm.
# If it's short enough:
# - After collecting an apple, seek the next one.
# - If the apple is in row 0,
#   - go all the way right, then down to row 0.
# - Else, if it's to the right,
#   - Go up or down to get in the same column, then go right to collect it.
# - Else, if it's in the same column, 
#   - if facing right, just go get it
#   - if facing up and apple is above, go get it. Same for down and below.
# - Else, it's to the left,
#   - go all the way right, then down to row 0.
# - The whole time we must keep the invariants above.


# TODO: NOTE: If we're facing East, go vertical first, then horizontal.
# If we're facing vertical, go East once, now we're facing east.

# ----

import util_afford
import util_exceptions
import util_snake
import util_traversal
import util_wait

def run_to_target(target: int) -> bool:

	if (_is_complete(target)):
		return _target_met(target)

	_run(target)

	return _target_met(target)

# Primary Functionality ----

def _run(target: int):

	def _setup():

		clear()
		set_world_size(16)

		# Till everything
		util_traversal.all_cells_multi(till)

		util_wait.wait_till_im_last()

		return

	def _takedown():
		clear()
		util_traversal.go_home()
		set_world_size(0) # type: ignore
		return

	_setup()

	while not _is_complete(target):
		_cycle()

	_takedown()

	return

def _cycle():

	change_hat(Hats.Dinosaur_Hat)

	apple_pos: tuple[int, int] = measure() # type: ignore

	_seek_apples(apple_pos)

	change_hat(Hats.Straw_Hat)

	util_traversal.go_home()

	return

# Snake Stuff ----

# Seeks apples until we can't move forward anymore
def _seek_apples(initial_apple_pos: tuple[int, int]):

	snake_length: int = 1
	area = get_world_size()
	area = area * area
	threshold_length: int = area // 4
	facing = North

	apple_pos: tuple[int, int] = initial_apple_pos

	while snake_length < threshold_length:

		facing = _move_to_next_apple(apple_pos, facing)

		if (facing == None):
			print("Early crash!")
			return

		quick_print("facing:", facing)

		if not util_snake.at_apple(apple_pos):
			util_exceptions.throw("_move_to_next_apple missed an apple")

		apple_pos = measure() # type: ignore
		snake_length += 1

		quick_print("next apple:", apple_pos)

		# Move past the apple to collect it
		# util_snake.zig()

	quick_print("LENGTH!")

	while util_snake.zig():
		continue

	return

def _move_to_next_apple(apple_pos: tuple[int, int], facing: Direction) -> Direction | None:

	# I think this only matters in the rare case that the apple moved directly in front of the snake's path
	if util_snake.at_apple(apple_pos):
		return facing
	
	end = get_world_size() - 1

	apple_x, apple_y = apple_pos

	# Bottom row
	if (apple_y == 0):
		quick_print("apple bottom row")
		return _move_to_bottom_row(apple_x, facing)

	# Apple is behind, go home
	if (apple_x < get_pos_x()):
		quick_print("go back home")
		facing = _move_to_bottom_row(0, facing)
		if (facing == None):
			return None

	# Now apple_x >= x pos

	x = get_pos_x()
	y = get_pos_y()

	# If in bottom row, go home first
	if (y == 0):
		facing = _move_to_bottom_row(0, facing)
		if (facing == None):
			return None

	# Bottom left corner
	if (x == 0 and y == 0):
		if not move(North):
			return None
		facing = North

	# Same column
	if (apple_x == x):
		quick_print("same col")
		return _apple_same_col(apple_pos, facing)

	# One column over
	if (apple_x == x + 1):
		quick_print("to the right 1")
		move(East)
		return _apple_same_col(apple_pos, East)

	# Apple is to the right more than 1
	move(East)
	facing = East
	x = get_pos_x()

	# We're facing east now, so we can move vertical first, then horizontal
	y = get_pos_y()
	if (apple_y < y):
		for _ in range(y - apple_y):
			move(South)

	# apple_y > y
	else:
		for _ in range(apple_y - y):
			move(North)

	quick_print("move east")

	# Now apple_y == y, and apple_x > x
	# x = get_pos_x()
	for _ in range(apple_x - x):
		move(East)
	return East

def _apple_same_col(apple_pos: tuple[int, int], facing: Direction) -> Direction | None:

	apple_x, apple_y = apple_pos
	y = get_pos_y()
	x = get_pos_x()
	end = get_world_size() - 1

	# If we can't get move to the apple, go all the way around to 0,0
	if (facing == North and apple_y < y) or (facing == South and apple_y > y) or (x == end and apple_y > y):
		facing = _move_to_bottom_row(0, facing)

		if (facing == None):
			return None

		# Now we're at 0,0. Move up to apple y
		while apple_y != get_pos_y():
			if not move(North):
				return None
			facing = North

		while apple_x != get_pos_x():
			if not move(East):
				return None
			facing = East

		return facing

	# Now, we can move to the apple.
	if (apple_y < y):
		for _ in range(y - apple_y):
			if not move(South):
				return None
		return South

	# apple_y > y
	else:
		for _ in range(apple_y - y):
			if not move(North):
				return None
		return North

# Apple most be in row 0
def _move_to_bottom_row(apple_x: int, facing: Direction) -> Direction | None:

	def _move_to_right_end() -> bool:
		
		while get_pos_x() < get_world_size() - 1:
			if not move(East):
				return False

		return True

	def _move_to_bottom_end() -> bool:
		
		while get_pos_y() > 0:
			if not move(South):
				return False

		return True

	x, y = get_pos_x(), get_pos_y()

	# If we're not in the bottom row, get in the bottom row
	if (y > 0):
		if not _move_to_right_end():
			return None
		if not _move_to_bottom_end():
			return None
		facing = South

	x, y = get_pos_x(), get_pos_y()

	if (x == apple_x):
		return facing

	# We're in the bottom row, apple may be to the left or right of snake
	if (get_pos_x() < apple_x):
		# Since apple is to the right, and we're in the bottom row,
		# snake must be shorter than world size.
		# Just immediately move up, then repeat this algorithm.
		if not move(North):
			return None
		
		return _move_to_bottom_row(apple_x, North)

	# Now we're in the bottom row, and apple is to the left.
	while get_pos_x() != apple_x:
		if not move(West):
			return None

	return West

# Aliases ----

def _is_complete(target: int) -> bool:
	return util_afford.is_complete(Items.Bone, target)

def _target_met(target: int) -> bool:
	return util_afford.target_met(Items.Bone, target)
