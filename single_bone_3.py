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
		set_world_size(8)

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
	threshold_length: int = area // 2

	apple_pos: tuple[int, int] = initial_apple_pos

	while snake_length < threshold_length:

		_move_to_next_apple(apple_pos)

		if not util_snake.at_apple(apple_pos):
			util_exceptions.throw("_move_to_next_apple missed an apple")

		apple_pos = measure() # type: ignore

		# print("BITE!")

		# Move past the apple to collect it
		util_snake.zig()

		snake_length += 1

	# print("LENGTH!")

	while util_snake.zig():
		continue

	return

def _move_to_next_apple(apple_pos: tuple[int, int]):

	# I think this only matters in the rare case that the apple moved directly infront of the snake's path
	if util_snake.at_apple(apple_pos):
		return
	
	end = get_world_size() - 1

	# Go until we're at a decision_node
	while get_pos_y() != end:
		if not util_snake.zig():
			return

		# We may find an apple on the way to next decision_node
		if util_snake.at_apple(apple_pos):
			return

	# Move right until apple (or 1 before)
	apple_x, apple_y = apple_pos
	target_x: int = apple_x

	# We go down on odds, up on evens. Apple will be below us, so if it's in an even, we go down just before
	if (apple_x % 2 == 0):
		target_x -= 1

	# If target is behind us, go around quick
	if (get_pos_x() > target_x or apple_y == 0):
		# print("Run home!")
		target_x = end

	# Move right to target (if it's behind us, we just skip to normal zig)
	while get_pos_x() < target_x:
		if not move(East):
			return
		
	# Normal zig algorithm until apple found or back to decision node
	while not util_snake.at_apple(apple_pos):
		if not util_snake.zig():
			break
		if get_pos_y() == end:
			_move_to_next_apple(apple_pos)
			return
	
	return

# Aliases ----

def _is_complete(target: int) -> bool:
	return util_afford.is_complete(Items.Bone, target)

def _target_met(target: int) -> bool:
	return util_afford.target_met(Items.Bone, target)
